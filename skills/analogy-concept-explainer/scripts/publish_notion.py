#!/usr/bin/env python3
"""Zero-dependency Notion publisher for analogy-concept-explainer (v2.1).

Features:
- Search accessible parent pages (`--search`, pages only by default; `--include-databases` opt-in)
- Auto-detect page vs database parent ID when creating a page
- Upload local PNG/JPG/WebP via Notion File Upload API (`/v1/file_uploads`)
- Convert Markdown (H1-H4, callouts, fenced code blocks, nested lists without resetting
  numbered-list indices, tables, block & inline LaTeX equations, links, bold/code spans)
  into native Notion blocks with 2000-char chunk splitting and clear HTTPError diagnostics.
"""

import argparse
import json
import mimetypes
import os
import re
import sys
import urllib.error
import urllib.request
import uuid
from pathlib import Path

NOTION_VERSION = "2022-06-28"
MAX_RICH_TEXT_LEN = 1900

MIME_MAP = {
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".webp": "image/webp",
    ".gif": "image/gif",
}

NOTION_CODE_LANGS = {
    "python", "py", "bash", "sh", "shell", "zsh", "javascript", "js", "typescript", "ts",
    "json", "yaml", "yml", "markdown", "md", "sql", "html", "css", "go", "rust", "java",
    "swift", "c", "c++", "cpp", "plain text", "mermaid", "diff", "toml", "xml",
}
LANG_ALIAS = {
    "py": "python", "sh": "bash", "zsh": "bash", "js": "javascript",
    "ts": "typescript", "yml": "yaml", "md": "markdown", "cpp": "c++", "txt": "plain text",
}


def load_token(token_file: str | None) -> str:
    if token_file:
        return Path(token_file).read_text(encoding="utf-8").strip()
    env_tok = os.environ.get("NOTION_TOKEN", "").strip()
    if env_tok:
        return env_tok
    raise SystemExit("Error: provide --token-file or set NOTION_TOKEN")


def notion_json(token: str, method: str, url: str, payload: dict | None = None) -> dict:
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(
        url,
        data=data,
        headers={
            "Authorization": f"Bearer {token}",
            "Notion-Version": NOTION_VERSION,
            "Content-Type": "application/json",
        },
        method=method,
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise SystemExit(f"Notion API {method} {url} failed ({exc.code}): {detail}") from exc


def guess_image_mime(path: Path) -> str:
    ext = path.suffix.lower()
    if ext in MIME_MAP:
        return MIME_MAP[ext]
    return mimetypes.guess_type(path.name)[0] or "image/png"


def upload_image(token: str, image_path: Path) -> str:
    content_type = guess_image_mime(image_path)
    created = notion_json(
        token,
        "POST",
        "https://api.notion.com/v1/file_uploads",
        {"filename": image_path.name, "content_type": content_type},
    )
    upload_id = created["id"]

    boundary = f"----NotionUpload{uuid.uuid4().hex}"
    body = (
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="file"; filename="{image_path.name}"\r\n'
        f"Content-Type: {content_type}\r\n\r\n"
    ).encode("utf-8") + image_path.read_bytes() + f"\r\n--{boundary}--\r\n".encode("utf-8")

    req = urllib.request.Request(
        f"https://api.notion.com/v1/file_uploads/{upload_id}/send",
        data=body,
        headers={
            "Authorization": f"Bearer {token}",
            "Notion-Version": NOTION_VERSION,
            "Content-Type": f"multipart/form-data; boundary={boundary}",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            sent = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise SystemExit(f"Notion file upload failed ({exc.code}): {detail}") from exc
    if sent.get("status") != "uploaded":
        raise RuntimeError(f"Image upload failed: {sent}")
    return upload_id


def _text_objs(content: str, bold: bool = False, code: bool = False, link: str | None = None) -> list[dict]:
    """Split text into <=1900 char Notion rich_text chunks to avoid HTTP 400."""
    if not content:
        return []
    out = []
    for start in range(0, len(content), MAX_RICH_TEXT_LEN):
        chunk = content[start : start + MAX_RICH_TEXT_LEN]
        text_obj: dict = {"content": chunk}
        if link:
            text_obj["link"] = {"url": link}
        out.append({
            "type": "text",
            "text": text_obj,
            "annotations": {
                "bold": bold,
                "italic": False,
                "strikethrough": False,
                "underline": False,
                "code": code,
                "color": "default",
            },
        })
    return out


INLINE_RE = re.compile(
    r"(\*\*`[^`]+`\*\*|`[^`]+`|\*\*(.+?)\*\*|\$(?!\s)([^$\n]+?)(?<!\s)\$|\[([^\]]+)\]\((https?://[^)]+)\))"
)


def parse_inline(text: str, force_bold: bool = False) -> list[dict]:
    """Parse **`code`**, `code`, **bold**, $inline equation$, and [text](url)."""
    out: list[dict] = []
    pos = 0
    for m in INLINE_RE.finditer(text):
        if m.start() > pos:
            out.extend(_text_objs(text[pos : m.start()], bold=force_bold))
        tok = m.group(0)
        if tok.startswith("**`") and tok.endswith("`**"):
            out.extend(_text_objs(tok[3:-3], bold=True, code=True))
        elif tok.startswith("`") and tok.endswith("`"):
            out.extend(_text_objs(tok[1:-1], bold=force_bold, code=True))
        elif tok.startswith("**") and tok.endswith("**"):
            out.extend(_text_objs(m.group(2), bold=True))
        elif tok.startswith("$") and tok.endswith("$"):
            out.append({"type": "equation", "equation": {"expression": m.group(3).strip()}})
        elif tok.startswith("["):
            out.extend(_text_objs(m.group(4), bold=force_bold, link=m.group(5)))
        pos = m.end()
    if pos < len(text):
        out.extend(_text_objs(text[pos:], bold=force_bold))
    return out or [{"type": "text", "text": {"content": ""}}]


def _indent_len(line: str) -> int:
    expanded = line.replace("\t", "    ")
    return len(expanded) - len(expanded.lstrip(" "))


def _normalize_code_lang(raw: str) -> str:
    lang = raw.strip().lower()
    lang = LANG_ALIAS.get(lang, lang)
    return lang if lang in NOTION_CODE_LANGS else "plain text"


def markdown_to_blocks(md: str, page_title: str = "") -> list[dict]:
    lines = md.splitlines()
    blocks: list[dict] = []
    i = 0

    # Strip leading duplicate H1 if it matches page_title
    while i < len(lines) and not lines[i].strip():
        i += 1
    if i < len(lines) and lines[i].strip().startswith("# "):
        h1_text = lines[i].strip()[2:].strip()
        if page_title and (h1_text == page_title.strip() or page_title.strip() in h1_text):
            i += 1

    while i < len(lines):
        raw_line = lines[i].rstrip()
        stripped = raw_line.strip()

        if not stripped:
            i += 1
            continue

        # Fenced code block ```lang ... ```
        if stripped.startswith("```"):
            lang = _normalize_code_lang(stripped[3:])
            code_lines = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i].rstrip("\r\n"))
                i += 1
            if i < len(lines):
                i += 1
            code_text = "\n".join(code_lines)
            blocks.append({
                "object": "block",
                "type": "code",
                "code": {
                    "rich_text": _text_objs(code_text) or [{"type": "text", "text": {"content": ""}}],
                    "language": lang,
                },
            })
            continue

        # Divider
        if stripped in ("---", "***", "___"):
            blocks.append({"object": "block", "type": "divider", "divider": {}})
            i += 1
            continue

        # Display equation $$ ... $$
        if stripped.startswith("$$"):
            if stripped.endswith("$$") and len(stripped) > 4:
                expr = stripped[2:-2].strip()
                i += 1
            else:
                expr_lines = [stripped[2:]]
                i += 1
                while i < len(lines) and not lines[i].strip().endswith("$$"):
                    expr_lines.append(lines[i])
                    i += 1
                if i < len(lines):
                    expr_lines.append(lines[i].strip()[:-2])
                    i += 1
                expr = "\n".join(expr_lines).strip()
            blocks.append({"object": "block", "type": "equation", "equation": {"expression": expr}})
            continue

        # Headings (H4 mapped to bold H3 since Notion supports H1-H3)
        if stripped.startswith("#### "):
            blocks.append({"object": "block", "type": "heading_3", "heading_3": {"rich_text": parse_inline(stripped[5:], force_bold=True)}})
            i += 1
            continue
        if stripped.startswith("### "):
            blocks.append({"object": "block", "type": "heading_3", "heading_3": {"rich_text": parse_inline(stripped[4:])}})
            i += 1
            continue
        if stripped.startswith("## "):
            blocks.append({"object": "block", "type": "heading_2", "heading_2": {"rich_text": parse_inline(stripped[3:])}})
            i += 1
            continue
        if stripped.startswith("# "):
            blocks.append({"object": "block", "type": "heading_1", "heading_1": {"rich_text": parse_inline(stripped[2:])}})
            i += 1
            continue

        # Callout / blockquote (`> ...`)
        if stripped.startswith("> "):
            quote_lines = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quote_lines.append(lines[i].strip().lstrip(">").strip())
                i += 1
            text = " ".join(quote_lines)
            blocks.append({
                "object": "block",
                "type": "callout",
                "callout": {
                    "rich_text": parse_inline(text),
                    "icon": {"type": "emoji", "emoji": "💡"},
                    "color": "blue_background" if not blocks else "yellow_background",
                },
            })
            continue

        # Markdown table
        if stripped.startswith("|") and stripped.endswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|") and lines[i].strip().endswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-+:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            if rows:
                width = max(len(r) for r in rows)
                table_children = []
                for r in rows:
                    padded = r + [""] * (width - len(r))
                    table_children.append({
                        "type": "table_row",
                        "table_row": {"cells": [parse_inline(c) for c in padded]},
                    })
                blocks.append({
                    "object": "block",
                    "type": "table",
                    "table": {
                        "table_width": width,
                        "has_column_header": True,
                        "has_row_header": False,
                        "children": table_children,
                    },
                })
            continue

        # List items (bullet or numbered) with 1-level nested children support
        indent = _indent_len(raw_line)
        is_bullet = stripped.startswith("- ") or stripped.startswith("* ")
        m_num = re.match(r"^\d+\.\s+(.*)$", stripped)
        if is_bullet or m_num:
            if is_bullet:
                btype = "bulleted_list_item"
                content = stripped[2:]
            else:
                btype = "numbered_list_item"
                content = m_num.group(1)
            item_block = {"object": "block", "type": btype, btype: {"rich_text": parse_inline(content)}}
            if indent >= 2 and blocks and blocks[-1].get("type") in ("bulleted_list_item", "numbered_list_item"):
                parent_type = blocks[-1]["type"]
                blocks[-1][parent_type].setdefault("children", []).append(item_block)
            else:
                blocks.append(item_block)
            i += 1
            continue

        # Default paragraph
        blocks.append({"object": "block", "type": "paragraph", "paragraph": {"rich_text": parse_inline(stripped)}})
        i += 1

    return blocks


def search_pages(token: str, query: str, include_databases: bool = False) -> None:
    payload: dict = {"page_size": 30}
    if query:
        payload["query"] = query
    if not include_databases:
        payload["filter"] = {"property": "object", "value": "page"}
    res = notion_json(token, "POST", "https://api.notion.com/v1/search", payload)
    for r in res.get("results", []):
        obj = r.get("object")
        title = ""
        if obj == "database":
            title = "".join(t.get("plain_text", "") for t in r.get("title", []))
        else:
            for v in r.get("properties", {}).values():
                if v.get("type") == "title":
                    title = "".join(t.get("plain_text", "") for t in v.get("title", []))
                    break
        ptype = r.get("parent", {}).get("type")
        print(f"[{obj}] id={r['id']} | title={title!r} | parent={ptype}")


def resolve_parent(token: str, parent_id: str, parent_type: str) -> tuple[dict, str]:
    """Return (parent_payload, title_property_name) supporting both page and database parents."""
    if parent_type == "page":
        return {"page_id": parent_id}, "title"
    if parent_type == "database":
        db = notion_json(token, "GET", f"https://api.notion.com/v1/databases/{parent_id}")
        title_prop = next((k for k, v in db.get("properties", {}).items() if v.get("type") == "title"), "Name")
        return {"database_id": parent_id}, title_prop

    # Auto-detect: try page first, fall back to database
    req = urllib.request.Request(
        f"https://api.notion.com/v1/pages/{parent_id}",
        headers={"Authorization": f"Bearer {token}", "Notion-Version": NOTION_VERSION},
        method="GET",
    )
    try:
        with urllib.request.urlopen(req, timeout=15):
            return {"page_id": parent_id}, "title"
    except urllib.error.HTTPError:
        db = notion_json(token, "GET", f"https://api.notion.com/v1/databases/{parent_id}")
        title_prop = next((k for k, v in db.get("properties", {}).items() if v.get("type") == "title"), "Name")
        return {"database_id": parent_id}, title_prop


def main() -> None:
    ap = argparse.ArgumentParser(description="Publish an analogy explainer article + image to Notion.")
    ap.add_argument("--token-file", help="Path to file containing Notion Integration Token")
    ap.add_argument("--search", nargs="?", const="", help="Search accessible Notion pages and exit")
    ap.add_argument("--include-databases", action="store_true", help="Also include databases in --search results")
    ap.add_argument("--parent-id", help="Parent Notion page or database ID")
    ap.add_argument("--parent-type", choices=["auto", "page", "database"], default="auto", help="Parent type (default: auto)")
    ap.add_argument("--title", help="New Notion page title")
    ap.add_argument("--icon", default="🧩", help="Page emoji icon")
    ap.add_argument("--markdown", help="Path to Markdown article file")
    ap.add_argument("--image", help="Optional local image path to upload and embed near top")
    ap.add_argument("--image-caption", default="", help="Optional caption for the embedded image")
    args = ap.parse_args()

    token = load_token(args.token_file)

    if args.search is not None:
        search_pages(token, args.search, include_databases=args.include_databases)
        return

    if not args.parent_id or not args.title or not args.markdown:
        ap.error("--parent-id, --title, and --markdown are required unless using --search")

    blocks = markdown_to_blocks(Path(args.markdown).read_text(encoding="utf-8"), page_title=args.title)

    if args.image:
        upload_id = upload_image(token, Path(args.image))
        img_block = {
            "object": "block",
            "type": "image",
            "image": {
                "type": "file_upload",
                "file_upload": {"id": upload_id},
                **({"caption": parse_inline(args.image_caption)} if args.image_caption else {}),
            },
        }
        insert_at = 1 if blocks and blocks[0].get("type") == "callout" else 0
        blocks.insert(insert_at, img_block)

    parent_payload, title_prop = resolve_parent(token, args.parent_id, args.parent_type)

    page = notion_json(
        token,
        "POST",
        "https://api.notion.com/v1/pages",
        {
            "parent": parent_payload,
            "icon": {"type": "emoji", "emoji": args.icon},
            "properties": {title_prop: {"title": parse_inline(args.title)}},
            "children": blocks[:100],
        },
    )
    page_id = page["id"]

    for start in range(100, len(blocks), 100):
        notion_json(
            token,
            "PATCH",
            f"https://api.notion.com/v1/blocks/{page_id}/children",
            {"children": blocks[start : start + 100]},
        )

    print("PAGE_ID:", page_id)
    print("PAGE_URL:", page["url"])


if __name__ == "__main__":
    main()
