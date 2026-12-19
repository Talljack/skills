# Skills

Reusable Agent Skills for focused workflows. Skills in this repository follow the open `SKILL.md` format and work with Codex, Claude Code, Cursor, OpenCode, Gemini CLI, Antigravity, and Hermes Agent.

## Quick Install

Install via `skills` CLI:

```bash
npx skills add Talljack/skills
```

Or clone and install any individual skill to your agent's native skill directory:

```bash
git clone https://github.com/Talljack/skills.git
cd skills
./scripts/install.sh product-readme-writer --tool claude-code
```

## Included Skills (19)

### Adversarial Review & Execution

| Skill | Description |
| --- | --- |
| [`product-adversarial-council`](skills/product-adversarial-council/SKILL.md) | Code-grounded, 2-round adversarial multi-persona product & architecture debate with a binding Leader Verdict for Web SaaS or iOS apps. |
| [`blog-adversarial-council`](skills/blog-adversarial-council/SKILL.md) | 3-role adversarial technical blog review (Tech Veteran × Learner Dev × Logic & Readability Editor) outputting a paragraph-anchored P0/P1/P2 verdict. |
| [`council-verdict-executor`](skills/council-verdict-executor/SKILL.md) | Execute, polish, and verify all approved P0/P1 items from a `product-adversarial-council` Leader Verdict end-to-end. |

### Docs, Writing & Visual Explainers

| Skill | Description |
| --- | --- |
| [`product-readme-writer`](skills/product-readme-writer/SKILL.md) | Write, audit, or rewrite high-converting GitHub & product READMEs (EN or bilingual) across 7 product archetypes, with zero-dep `scripts/audit-readme.mjs`. |
| [`analogy-concept-explainer`](skills/analogy-concept-explainer/SKILL.md) | Turn complex technical, AI, or engineering concepts into analogy-driven explainers with numeric comparisons and 16:9 editorial infographics. |
| [`notion-diary-correction`](skills/notion-diary-correction/README.md) | Correct English diary entries in Notion, preserve the original, and add a polished American-English version with Chinese explanations. |

### AI Agent & Prompt Engineering

| Skill | Description |
| --- | --- |
| [`ai-agent-feature-playbook`](skills/ai-agent-feature-playbook/SKILL.md) | End-to-end engineering, UX, cost-control, and 6-Step Ratchet Self-Iteration Playbook for multi-turn AI Chat and Agents in Web SaaS and iOS apps. |
| [`app-ai-prompt-iterator`](skills/app-ai-prompt-iterator/SKILL.md) | Production-verified App AI Prompt Self-Iteration System: Edge Prompt & Quota Server, concurrent benchmark runner, deterministic judges, and feedback fixtures. |

### Indie SaaS & iOS Ship Playbooks

| Skill | Description |
| --- | --- |
| [`saas-indie-growth-playbook`](skills/saas-indie-growth-playbook/SKILL.md) | End-to-end indie Web SaaS playbook across positioning, Next.js + Supabase + Stripe/Creem + Vercel build, and multi-platform launch distribution. |
| [`saas-security-audit`](skills/saas-security-audit/SKILL.md) | Pre-launch security, billing, data-integrity, AI cost-control, SEO, and 390px mobile / Light-Dark UX red-line audit for Next.js + Supabase SaaS. |
| [`saas-stripe-billing-loop`](skills/saas-stripe-billing-loop/SKILL.md) | Production-safe Stripe / Creem payment loop: authenticated checkout, idempotent 5-event webhooks with Lifetime protection, Billing Portal, and live smoke tests. |
| [`saas-og-viral-assets`](skills/saas-og-viral-assets/SKILL.md) | Multi-size dynamic `next/og` posters, DB-backed SVG trust badges, and 1-line Shadow-DOM embeddable widgets with `?ref=` attribution. |
| [`ios-indie-app-workflow`](skills/ios-indie-app-workflow/SKILL.md) | Complete 8-stage indie iOS app lifecycle workflow from idea & HTML design boards to Swift 6 + StoreKit 2 + real-device QA & App Store launch. |
| [`ios-indie-growth-playbook`](skills/ios-indie-growth-playbook/SKILL.md) | Reusable indie iOS app monetization, StoreKit 2 paywalls, scheduled AI triggers, ASO, retention, JSON backup/restore, and App Store release checklists. |

### Indie Growth, Curation & Zero-Leak Secrets

| Skill | Description |
| --- | --- |
| [`keybox-secrets`](skills/keybox-secrets/SKILL.md) | Zero-leak secrets workflow for AI Agents using KeyBox (`keybox` MCP server and `kb` CLI) so plaintext API keys never enter LLM context or `.env` files. |
| [`indie-first-dollar`](skills/indie-first-dollar/SKILL.md) | $0 to $1 indie hacker launch & conversion workflow powered by indiehackers.cv: 5-second landing page roast, direct Hero rewrite, pre-launch red-line scan, and 6-platform anti-ban launch copy. |
| [`indie-content-repurposer`](skills/indie-content-repurposer/SKILL.md) | Repurpose a single product launch, milestone, or curated tool into platform-native, zero-AI-cliché posts for X, Xiaohongshu, Jike, and V2EX. |
| [`indie-story-curator`](skills/indie-story-curator/SKILL.md) | Discover, verify, and synthesize real profitable indie hacker projects and founder growth stories into structured bilingual teardowns. |
| [`indie-toolkit-curator`](skills/indie-toolkit-curator/SKILL.md) | Discover, filter, deduplicate, and structure high-signal indie dev tools, Agent Skills, MCP servers, and AI cost-control utilities. |

## Supported Agents

| Agent | Default install location | Install command |
| --- | --- | --- |
| Codex | `~/.agents/skills` | `./scripts/install.sh <skill> --tool codex` |
| Claude Code | `~/.claude/skills` | `./scripts/install.sh <skill> --tool claude-code` |
| OpenCode | `~/.config/opencode/skills` | `./scripts/install.sh <skill> --tool opencode` |
| Gemini CLI | `./.gemini/skills` in the current project | `./scripts/install.sh <skill> --tool gemini-cli` |
| Hermes Agent | `~/.hermes/skills` | `./scripts/install.sh <skill> --tool hermes` |

To install into a specific project, use `--project`:

```bash
./scripts/install.sh product-readme-writer --tool claude-code --project /path/to/project
```

Use `--tool all` to install to every supported agent's default location. See [Compatibility](docs/COMPATIBILITY.md) for discovery paths and details.

## Contributing

Contributions are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md), keep each skill focused, and run the validation scripts before opening a pull request:

```bash
./scripts/validate-skills.sh
./scripts/smoke-test-installer.sh
```

## Security

Never commit API tokens, browser cookies, saved authentication state, or personal data. See [SECURITY.md](SECURITY.md) for vulnerability reporting.

## License

This project is licensed under the [MIT License](LICENSE).
