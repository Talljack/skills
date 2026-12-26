---
name: keybox-secrets
description: Use KeyBox (`keybox` MCP server first; `kb` CLI only as fallback) whenever a task needs API keys, tokens, multi-account credentials, OAuth secrets, or developer notes (like IPs/ports). Guarantees zero plaintext secrets ever enter the LLM context window, chat logs, or `.env` files.
---

# KeyBox — MCP-First Zero-Leak Secrets Workflow for AI Agents

Use **KeyBox** (macOS encrypted vault + Touch ID broker) whenever a coding, deployment, or API task requires credentials, tokens, or project environment variables.

## Hard Security & Tool Priority Rules (NEVER Violate)

1. **MCP FIRST (Do NOT Shell Out to `kb` CLI When MCP Is Loaded)**: Always invoke `keybox` MCP tools (`keybox_list_entries`, `keybox_http_request`, `keybox_run_command`, `keybox_get_public_info`, `keybox_scan_repo`) directly instead of running `kb` commands in a shell. Reserve `kb` CLI strictly for human-interactive terminal tasks (`kb init`, `kb trust`, `kb push`) or environments without MCP.
2. **NEVER ask the user to paste raw API keys, tokens, or passwords into chat.**
3. **NEVER read plaintext secret files** (`.env`, `.env.local`, `.env.production`, `secrets.json`) when KeyBox is available.
4. **NEVER attempt to print or extract raw secret values** into the LLM context window (`kb get` and `kb copy` require an interactive human TTY + Touch ID and are intentionally blocked for agents).

## Step-by-Step Usage (MCP-First)

### 1. Discover Available Secrets (`keybox_list_entries`)

- **MCP (Preferred)**:
  `keybox_list_entries(query: "<provider, project, account, or natural-language note>")`
- *No-MCP Fallback*: `kb search "stripe test" --json` or `kb ls --provider openai --json`

Only metadata, field keys, default environment variable names, and masked previews (`sk-pro...9a2f`) are returned. Website logins, Passkeys, and bank cards are permanently hidden from MCP.

### 2. Call Authenticated REST / HTTPS APIs (`keybox_http_request` — Zero Shell!)

Always prefer `keybox_http_request` over running `curl` in a shell: it never spawns a shell process and enforces per-entry **Domain Pinning** inside the local KeyBox Broker:

```json
{
  "method": "GET",
  "url": "https://api.stripe.com/v1/balance",
  "headers": {
    "Authorization": "Bearer {{stripe/test}}"
  }
}
```
Placeholders `{{slug}}` and `{{slug.field}}` expand strictly in memory and are redacted from response headers and bodies.

### 3. Execute Tests & Dev Commands (`keybox_run_command`)

- **Auto-load project `.keybox.toml` via MCP** (no need to list every env var when `cwd` has a trusted `.keybox.toml`):
  ```json
  {
    "command": "pnpm test",
    "cwd": "/path/to/project"
  }
  ```
- **Or pass explicit `refs` (with optional `env` override)**:
  ```json
  {
    "refs": ["openai/prod", "stripe/test"],
    "command": "pnpm test",
    "cwd": "./packages/api"
  }
  ```
- *No-MCP Fallback*: `kb run -- pnpm test` or `kb run -w openai/prod -- pnpm test`

KeyBox prompts for macOS Touch ID approval when required, enforces `CommandExfiltrationGuard`, injects secrets strictly into child-process memory, and scrubs `stdout`/`stderr` live (`[REDACTED:<slug>]`).

### 4. Read Non-Secret Dev Notes & Public Metadata (`keybox_get_public_info`)

For non-secret notes (staging hostnames/ports) or public fields (`client_id`, `username`, `url`, `NEXT_PUBLIC_*`):
- **MCP (Preferred)**: `keybox_get_public_info(slug: "note/staging-bastion")` or `keybox_get_public_info(slug: "oauth/github-app", field: "client_id")`
*(Requesting any secret field via `keybox_get_public_info` is denied by policy.)*

### 5. Audit Repo Leaks & Guide Human-TTY Onboarding (`keybox_scan_repo`)

- **Audit via MCP (Preferred)**: `keybox_scan_repo(path: "./")` (scans 60+ API key prefixes, PEM keys, DB URIs & `.env` exposure with zero plaintext).
- **Human-TTY Terminal Commands** (for one-time repo setup or production cloud sync):
  ```bash
  kb setup                                    # Auto-wire Claude Code, Cursor, Codex, Windsurf, Antigravity MCP
  kb init --from .env.local && kb trust       # Migrate .env into vault & trust .keybox.toml SHA-256
  kb guard install                            # Install <15ms Git pre-commit secret guard
  kb push <vercel|gh|wrangler> --env prod     # Push secrets via memory stdin + Touch ID
  ```
