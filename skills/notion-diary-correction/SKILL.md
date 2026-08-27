---
name: notion-diary-correction
description: "Correct English diary entries stored in Notion and add a polished American-English version plus a Chinese explanation table. Use when a user asks to process a Notion diary page or reuse this diary-correction format."
---

# Notion Diary Correction

Use the `ntn` CLI to read and, only when the user authorizes an edit, update the specified Notion page.

## Page Format

Preserve the original diary entry at the top of the page. Add the following after a horizontal rule:

1. `## Corrected Version (American English)` followed by a natural, polished rewrite that retains the author's meaning, tone, and first-person perspective.
2. A horizontal rule (`---`) after the corrected version.
3. `## Detailed Corrections` followed by a three-column table: `Original`, `Correction`, and `Why`.

Write concise Chinese explanations in the `Why` column. Cover meaningful grammar, word-choice, and natural-expression changes; do not force a row for every minor punctuation change. Avoid duplicating paragraphs or changing the page title unless the user asks.

## Notion Access

Use `zsh -ic` for `ntn` commands when the user has configured `NOTION_API_TOKEN` in `.zshrc`. Do not print, log, or store the token. Read with:

```zsh
zsh -ic 'ntn pages get <page-id>'
```

When a reference page is provided, read it first and match its useful structural conventions without copying accidental errors or duplicated content. Draft the complete Markdown locally, then update the requested page with:

```zsh
zsh -ic 'ntn pages edit <page-id> < /absolute/path/to/draft.md'
```

Re-read the page after a successful edit to verify that the corrected-version heading, divider, and correction table were saved. If the Notion API fails transiently, retry once; if it still fails, report the failure and do not claim the page changed.

## Boundaries

Do not alter a Notion page merely to demonstrate the workflow. Ask for or infer a clear request to edit the named page. If the user only asks for a correction, return the formatted result without writing to Notion.
