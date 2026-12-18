---
name: indie-toolkit-curator
description: >-
  Discover, filter, deduplicate, and structure high-signal indie developer tools, AI Agent Skills,
  MCP servers, UI component libraries, AI API cost-control utilities, and indie ops/payment tools.
  Use when asked to "curate indie tools", "find new Agent Skills or MCP servers", "update the
  indie toolkit", "daily toolkit curation", "挖掘好用工具/Skills/MCP", or "更新独立开发工具箱".
---

# Indie Toolkit Curator (独立开发工具 / Skills / MCP 挖掘引擎)

An atomic 4-step workflow for continuously discovering, vetting, and structuring **high-signal developer tools, Agent Skills, and MCP servers** without filling your directory with hype or duplicates.

---

## Step 1: High-Signal Source Discovery (多源挖掘)

Scan focused developer sources rather than generic AI hype lists:
- **GitHub Search & Trending**: Filter by active maintenance (`pushed >= last 90 days`), real adoption (`stars >= 150` for tools, `>= 50` for niche MCPs/Skills), and topics: `agent-skills`, `claude-skills`, `mcp-server`, `model-context-protocol`, `shadcn`, `nextjs`, `ai-sdk`, `indie-hacker`.
- **Developer Launchpads**: Hacker News (`Show HN`), Product Hunt (Developer Tools / AI), awesome lists (`awesome-mcp-servers`, `awesome-claude-code`, `awesome-shadcn-ui`).

---

## Step 2: Quality & Anti-Bloat Filter (含金量过滤与去重)

Reject candidates that fail any of these gates:
1. **No Thin Wrappers / Empty Demos**: Must have clear docs, real installation instructions, and an active repo or production site.
2. **Strict Deduplication**: Normalize URLs (`strip protocol, www., trailing slash, query params`) and compare against both static base items and previously curated items so veteran tools are never re-badged as `AI NEW`.
3. **One Tool Per Card**: Never bundle 3 unrelated tools into a single card (`Tool A / Tool B / Tool C`). Split each tool into its own searchable, rankable card with its own direct link and install command.

---

## Step 3: Standardized Action Card Schema (卡片化与安装命令提取)

Classify every approved tool into **one** clear category and extract copy-pasteable utility:
- **Categories**:
  - `skills` (ONLY genuine Agent Skills / `SKILL.md` packs & AI coding-agent workflows — never misclassify generic note/snippet apps)
  - `mcp` (MCP Servers — separated cleanly from Agent Skills!)
  - `design` (UI libraries, icons, design systems)
  - `ai_cost` (LLM routers, cheap models, token observability)
  - `ios` (SwiftUI, StoreKit 2 / RevenueCat / Superwall, ASO)
  - `global` (MoR payments, global compliance, email, auth)
  - `ops_risk` (Sentry, analytics, uptime, anti-bot Turnstile)
- **Required Fields**:
  - `id`, `name`, `category`, `url`, `stars` (if GitHub)
  - `badge` (`zh`/`en`): 2–4 word positioning tag (e.g., `免费开源`, `MoR 免公司`)
  - `pricing` (`zh`/`en`): Honest free tier + paid floor (e.g., `免费 3k 封/月`, `开源免费`)
  - `installCmd` (optional): Exact 1-click CLI command (`npx ...`, `claude mcp add ...`, `pnpm add ...`) — verify command syntax from official README before including!
  - `summary` (`zh`/`en`): 1 crisp sentence explaining what painful job it solves
  - `proTip` (`zh`/`en`): 1 candid, battle-tested practitioner tip ("when to use it & what pitfall to avoid" — never copy-paste marketing slogans)

---

## Step 4: Persist & Monitor (轻量持久化与质量巡检)

- **Zero-DDL Persistence**: Store AI-curated additions in Supabase Storage JSON (e.g., `toolkit/curated-toolkit.json`) merged at runtime with the curated core list, capped to fresh high-signal items (e.g., max 2–4 new items/day).
- **Daily Quality Check**: Verify `addedCount`, zero duplicate URLs, valid categories, non-empty `zh`/`en` summaries, and live `HTTP 200` on the toolkit API endpoint.
