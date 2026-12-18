---
name: keybox-secrets
description: Use KeyBox (`keybox` MCP server and `kb` CLI) whenever a task needs API keys, tokens, multi-account credentials, OAuth secrets, website logins, or developer notes (like IPs/ports). Guarantees zero plaintext secrets ever enter the LLM context window, chat logs, or `.env` files.
---

# KeyBox — Zero-Leak Secrets Workflow for AI Agents

The user stores all API keys, multi-account tokens, OAuth credentials, project signing passwords, website logins, and dev notes in **KeyBox** (macOS encrypted vault + Touch ID broker).

## Hard Security Rules (NEVER Violate)
1. **NEVER ask the user to paste raw API keys, tokens, or passwords into chat.**
2. **NEVER read plaintext secret files** (`test.txt`, `.env`, `.env.local`, `.env.production`) when KeyBox is available.
3. **NEVER attempt to extract or print raw secret values** into the LLM context window (`kb get` and `kb copy` are human-only TTY + Touch ID commands and are intentionally blocked for agents).
4. **ALWAYS use KeyBox handles (`slug`)** + runtime child-process injection or brokered HTTP requests so secrets stay strictly in memory and outputs are automatically redacted.

## Step-by-Step Usage

### 1. Discover Available Secrets by Natural Language
Prefer the `keybox` MCP server when loaded; otherwise use `kb` CLI:
- **MCP**: `keybox_list_entries(query: "<natural language, account, project, or provider>")`
  - Matches across `slug`, `title`, `provider`, `account`, `project`, `tags`, and natural-language `notes` (descriptions).
- **CLI**:
  ```bash
  kb search "wheremymoney resend" --json
  kb ls --provider supabase --json
  kb show stripe/test --json
  ```
Only metadata, field names, default environment variable names, and masked previews (`sk_tes...sv81`) are returned.

### 2. Read Non-Secret Dev Notes & Public Metadata
For non-secret notes (e.g. `note/福田文体中心` IP address) or public credential fields (`client_id`, `username`, `url`, `NEXT_PUBLIC_*`):
- **MCP**: `keybox_get_public_info(slug: "note/福田文体中心")` or `keybox_get_public_info(slug: "oauth/indie-hackers", field: "client_id")`
- **CLI**: `kb get note/福田文体中心`

*(Requesting any secret field via `keybox_get_public_info` is intentionally denied by policy.)*

### 3. Execute Commands with Secrets (Zero-Leak Child Process Injection)
- **MCP** (preferred):
  ```json
  keybox_run_command({
    "refs": ["openai/prod", "resend/wheremymoney"],
    "command": "pnpm test",
    "cwd": "/path/to/project"
  })
  ```
- **CLI**:
  ```bash
  # Inject default env vars automatically
  kb run -w openai/prod -w resend/wheremymoney -- pnpm test

  # Custom env var mapping (`slug:CUSTOM_ENV` or `slug.field:CUSTOM_ENV`)
  kb run -w 轻巧盒子-app/default:QINGQIAO_SECRET -- ./deploy.sh

  # Auto-load project `.keybox.toml` (safe to commit to Git; contains only slug refs)
  kb run -- pnpm dev
  ```
- KeyBox triggers a macOS Touch ID / approval popup when needed, injects secrets strictly into child-process memory, and streams `stdout`/`stderr` through `StreamRedactor` (replacing raw, URL-encoded, and Base64 secret occurrences with `[REDACTED:<slug>]`).

### 4. Make Authenticated HTTP Requests Without Shell Leakage
- **MCP**:
  ```json
  keybox_http_request({
    "method": "GET",
    "url": "https://api.stripe.com/v1/balance",
    "headers": {
      "Authorization": "Bearer {{stripe/test}}"
    }
  })
  ```
  Placeholders `{{slug}}` and `{{slug.field}}` are expanded strictly in memory and redacted from response headers/body.

### 5. Help Users Tag/Describe Entries for Future Discovery
If an entry lacks a clear natural-language description, suggest or run:
```bash
kb describe <slug> "用于 WhereMyMoney 生产环境发邮件"
```
