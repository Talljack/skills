# Indie Web SaaS Battle-Tested Toolbox & Stack Guide (独立开发实战工具箱)

Curated, low-cost, production-proven stack for taking an indie Web SaaS from **$0 MVP → $10k+ MRR** with minimal recurring burn.

---

## 1. Core Full-Stack Foundation ($0 Starter Tier)

| Layer | Recommended Default | Free-Tier Ceiling | Why Indie Makers Pick It |
| :--- | :--- | :--- | :--- |
| **Framework** | **Next.js (App Router) + TypeScript** | Free / OSS | Unified SSR SEO, API routes, dynamic OG PNGs (`next/og`), middleware custom domains. |
| **DB / Auth / Storage** | **Supabase** | 500MB DB, 50k MAU, 1GB Storage | Postgres + RLS + Google/GitHub/Email Auth + Private Storage JSON for zero-DDL agile features. |
| **Hosting / Edge** | **Vercel** | Hobby free; Pro $20/mo | Zero-config deploys, preview URLs, Cron jobs, Web Analytics, instant custom domain TLS. |
| **Transactional Email** | **Resend** | 3,000 emails/mo (100/day) | Clean React/HTML templates, fast DNS verification (SPF/DKIM/DMARC), webhooks. |
| **DNS / WAF / Bot Shield** | **Cloudflare + Turnstile** | Free | Free DNS, DDoS protection, Turnstile invisible CAPTCHA to stop signup/API bots. |

---

## 2. UI Design & Component Stack (Zero "Generic AI Purple")

- **Styling & Primitives**: **Tailwind CSS** + **shadcn/ui** (copy-owned accessible components) + **Lucide React** icons.
- **High-Craft Motion & Polish**: **Magic UI**, **21st.dev**, **Aceternity UI** (pick 1–2 restrained hero/spotlight accents; never overload).
- **Visual Inspiration & Rapid Prototyping**: **Mobbin** (real production SaaS/iOS flows), **v0 by Vercel** (layout scaffolding).
- **Design Guardrails**: Restrained neutral canvas (`#F8F9FA` light / `#050507` dark) + 1 primary accent (`emerald`), tabular monospace numbers (`font-mono tabular-nums`), icon-first secondary buttons, zero FOUC `<head>` theme init script.

---

## 3. Essential AI Agent Skills & MCP Servers

### High-ROI Agent Skills (Reuse Across Every New SaaS)
| Category | Recommended Skills | When to Invoke |
| :--- | :--- | :--- |
| **Frontend & Taste** | `ui-ux-pro-max`, `gemini-frontend-design`, `taste-skill` | Before building any landing page, dashboard, or major UI redesign. |
| **Engineering & Perf** | `vercel-react-best-practices`, `systematic-debugging`, `verification-before-completion`, `test-driven-development` | Before writing complex state/payment/auth code or claiming a release is done. |
| **SEO & Copy Polish** | `seo-audit`, `humanizer`, `humanizer-zh` | Pre-launch SEO audit; de-AI-ifying launch posts for V2EX / X / HN / Reddit. |
| **Growth Playbooks** | `saas-indie-growth-playbook`, `ios-indie-growth-playbook` | End-to-end Web SaaS & iOS monetization, ASO, compliance, and cold-start ops. |
| **Content & Curation** | `indie-story-curator`, `indie-toolkit-curator`, `indie-content-repurposer` | Automated profitable story sourcing/verification, tool/MCP/skill discovery, and 4-platform launch repurposing. |
| **Secrets Safety** | `keybox-secrets` | Running commands/HTTP calls with API keys without leaking plaintext into chat or `.env`. |

### Must-Have MCP Servers
- **Context7 MCP**: Pull up-to-date official docs for Next.js / Supabase / Stripe / Tailwind (prevents hallucinated deprecated APIs).
- **Playwright / `agent-browser` MCP**: Automated `390px` mobile & Light/Dark visual verification and E2E flow checks.
- **Supabase MCP**: Inspect tables, RLS policies, and storage buckets directly.
- **GitHub MCP**: Manage PRs, issues, releases, and repo checks cleanly.
- **Firecrawl / Tavily**: Structured webpage extraction & live web research for AI Agents and daily content curation.

---

## 4. Global Payments & MoR Comparison Matrix (出海收款选型)

| Provider | Model | Company Required? | Typical Fees | Best For |
| :--- | :--- | :--- | :--- | :--- |
| **Stripe** | Payment Processor | Yes (US LLC / HK / SG / Atlas) | `2.9% + $0.30` (+ intl/FX) | Highest checkout conversion, Billing Portal, Radar anti-fraud, custom APIs. |
| **Creem.io** | **MoR** (auto global tax) | **No** (solo indie friendly) | `~3.9% + $0.40` | Chinese/global solo devs & AI SaaS without an overseas entity; fast approval. |
| **Paddle** | **MoR** (auto VAT/sales tax) | Sole prop / company | `5% + $0.50` | B2B SaaS needing automated global invoicing & enterprise tax compliance. |
| **Polar.sh** | **MoR** (Stripe-backed) | Individual / company | `4% + $0.40` | Open-source & developer tools; built-in license keys & GitHub perks. |
| **Lemon Squeezy** | **MoR** (Stripe-owned) | Individual / company | `5% + $0.50` | Digital templates, micro-SaaS, quick hosted checkouts. |

> **Golden Rule**: Start with **Creem / Polar / Paddle** if you don't have an overseas entity yet, or **Stripe** if you do. Always configure: dedicated Webhook per domain (5 events incl. `invoice.payment_failed`), active **Billing Portal**, idempotent order fulfillment, and subscription auto-cancel on account deletion.

---

## 5. AI API Cost-Control Stack & Architecture (AI 控本工具箱)

- **Model Tiering (Cut Spend 80%–90%)**:
  - **Bulk / High-Frequency (90% traffic)**: **DeepSeek V3 (`deepseek-chat`)** or **Gemini Flash / Flash-Lite** (structured JSON extraction, curation, copy generation, RAG Q&A).
  - **Complex Reasoning (10% traffic)**: Flagship models only when user explicitly triggers deep synthesis.
- **SDK & Observability**: **Vercel AI SDK** (streaming + structured outputs), **OpenRouter** (multi-model fallback), **Helicone** (per-user token cost tracking & caching).
- **4-Layer Anti-Drain Guardrails**:
  1. **Guest Trial Funnel**: 1–2 IP-hashed free queries/day to hook visitors before signup.
  2. **Signed-In Daily Quota + Pro Fair-Use Cap**: e.g., Free `10/day`, Pro `100/day` soft cap.
  3. **Domain Guardrail + Hard `max_tokens`**: Politely refuse off-topic prompts (`inScope: false`) without deducting quota; enforce strict `max_tokens` (`600–900`) and input length caps (`<= 400` chars).
  4. **Zero-Key Search Fallbacks**: Use **Tavily** (`1,000/mo` free) for Pro live research, automatically falling back to free Hacker News Algolia + GitHub Search APIs if unset.

---

## 6. Monitoring, Analytics, Fraud & Ops Stack (监控与风控)

| Need | Recommended Tools | Indie Rule of Thumb |
| :--- | :--- | :--- |
| **Error Tracking** | **Sentry** | Free tier (5k errors/mo) catches silent API/webhook crashes before users complain. |
| **Traffic & Funnels** | **Vercel Analytics** + **Plausible** or **PostHog** | Pair lightweight pageviews with first-party `profile_events` (`referrer` + clicks) so users see real ROI. |
| **Uptime & Cron Alerts** | **UptimeRobot** / **Better Stack** | Monitor `/api/health` every 5 min + schedule automated daily quality check on AI crons. |
| **Anti-Abuse / Fraud** | **Cloudflare Turnstile** + **Stripe Radar** | Block card-testing bots and anonymous API scraping; reject `rk_test_` keys on verification routes. |
| **Least-Privilege Secrets SOP** | **KeyBox** + Vercel Production Secrets | GitHub token: `read:user` only (zero write scopes); Stripe revenue check: `rk_live_` read-only only; upload via `vercel env add <NAME> --environment production --force` and **always redeploy** after adding env vars. |

---

## 7. Built-In Launch & Growth Utilities (发品与裂变工具箱)

- **Multi-Platform OG & Poster Engine (`next/og`)**: Auto-render `1200×630` (X/SEO), `1270×760` (Product Hunt), `1080×1350` (`3:4` Xiaohongshu/Jike), and `1080×1080` share cards directly from DB data (no fake query params).
- **Embeddable Trust Loops**: Profile + product-level SVG badges (`/api/badge/[u]/[p]`, visually separating `✓ Verified` vs `Self-Reported`) and 1-line Shadow-DOM website widget tagged with `?ref=badge` / `?ref=widget`.
- **Directory Launch Accelerator**: Keep a 50–60+ high-DR directory tracker with a **1-click Quick-Fill Copy Capsule** (Name / URL / 40c / 140c / 500c pitch) + live **DoFollow Backlink Liveness Checker**.
