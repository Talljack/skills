---
name: keybox-secrets
description: Use KeyBox (`keybox` MCP server and `kb` CLI) whenever a task needs API keys, tokens, multi-account credentials, OAuth secrets, or developer notes (like IPs/ports). Guarantees zero plaintext secrets ever enter the LLM context window, chat logs, or `.env` files.
---

# KeyBox — Zero-Leak Secrets Workflow for AI Agents

Use **KeyBox** (macOS encrypted vault + Touch ID broker) whenever a coding, deployment, or API task requires credentials, tokens, or project environment variables.

## Hard Security Rules (NEVER Violate)

1. **NEVER ask the user to paste raw API keys, tokens, or passwords into chat.**
2. **NEVER read plaintext secret files** (`.env`, `.env.local`, `.env.production`, `secrets.json`) when KeyBox is available.
3. **NEVER attempt to print or extract raw secret values** into the LLM context window (`kb get` and `kb copy` require an interactive human TTY + Touch ID and are intentionally blocked for agents).
4. **ALWAYS use KeyBox handles (`slug`)** with runtime child-process injection or brokered HTTP requests so secrets exist strictly in memory and outputs are automatically redacted.

## Step-by-Step Usage

### 1. Discover Available Secrets (Zero-Plaintext Metadata)

Prefer the `keybox` MCP server when loaded; otherwise use the `kb` CLI:

- **MCP**: `keybox_list_entries(query: "<provider, project, account, or natural-language note>")`
- **CLI**:
  ```bash
  kb search "stripe test" --json
  kb ls --provider openai --json
  kb show openai/prod --json
  ```

Only metadata, field keys, default environment variable names, and masked previews (`sk-pro...9a2f`) are returned. Website logins, Passkeys, and bank cards are hidden from MCP by default.

### 2. Read Non-Secret Dev Notes & Public Metadata

For non-secret notes (such as staging hostnames or ports) or public fields (`client_id`, `username`, `url`, `NEXT_PUBLIC_*`):

- **MCP**: `keybox_get_public_info(slug: "note/staging-bastion")` or `keybox_get_public_info(slug: "oauth/github-app", field: "client_id")`
- **CLI**: `kb get note/staging-bastion`

*(Requesting any secret field via `keybox_get_public_info` is denied by policy.)*

### 3. Execute Commands with Secrets (Memory-Only Child Injection)

- **MCP** (preferred):
  ```json
  {
    "refs": ["openai/prod", "stripe/test"],
    "command": "pnpm test",
    "cwd": "./packages/api"
  }
  ```
  *(Tool: `keybox_run_command`)*

- **CLI**:
  ```bash
  # Inject default environment variables automatically
  kb run -w openai/prod -w stripe/test -- pnpm test

  # Custom env var mapping (`slug:CUSTOM_ENV` or `slug.field:CUSTOM_ENV`)
  kb run -w resend/prod:RESEND_API_KEY -- ./scripts/smoke-test.sh

  # Auto-load trusted project `.keybox.toml` (safe to commit; contains only slug handles)
  kb run -- npm run dev
  ```

KeyBox prompts for macOS Touch ID approval when required, injects secrets strictly into child-process memory, and filters `stdout`/`stderr` through real-time stream redaction (replacing raw, URL-encoded, and Base64 secret values with `[REDACTED:<slug>]`).

### 4. Make Authenticated HTTP Requests Without Shell Leakage

- **MCP** (`keybox_http_request`):
  ```json
  {
    "method": "GET",
    "url": "https://api.stripe.com/v1/balance",
    "headers": {
      "Authorization": "Bearer {{stripe/test}}"
    }
  }
  ```
  Placeholders `{{slug}}` and `{{slug.field}}` expand in the local KeyBox Broker after domain allowlist verification and Touch ID approval.

### 5. Bootstrap Zero-`.env` Repositories, Guard Commits & Sync to Cloud

- Auto-wire Claude Code, Cursor, Codex CLI, Windsurf, and Antigravity to KeyBox MCP:
  ```bash
  kb setup
  ```
- Scan a repository for hardcoded secrets / `.env` exposure (zero plaintext printed) and install a `<15ms` Git pre-commit guard:
  - **MCP**: `keybox_scan_repo(path: "./")`
  - **CLI**:
    ```bash
    kb scan
    kb guard install
    ```
- Migrate `.env.local` / `.env.production` into multi-environment `.keybox.toml` (`[env]` + `[env.prod]`) and push secrets via in-memory `stdin` to Vercel, GitHub Actions, or Cloudflare Workers:
  ```bash
  kb init
  kb init --env prod --from .env.production
  kb trust
  kb run -- npm run dev
  kb push vercel --env prod
  ```
