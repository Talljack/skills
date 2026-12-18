---
name: saas-indie-growth-playbook
description: >-
  End-to-end indie Web SaaS playbook across 3 stages: (1) Positioning & Cold-Start Avoidance,
  (2) Next.js + Supabase + Stripe/Creem + Vercel + AI Build (zero-FOUC Light/Dark theme, bilingual i18n,
  modal auth, 390px mobile, live webhooks, billing portal, server-side paywalls & AI guardrails), and
  (3) Launch Distribution (X/PH/HN/Reddit/V2EX/即刻/小红书), SEO, Email & Operations.
  Use when planning, building, monetizing, promoting, or launching any web SaaS, micro-SaaS, or directory.
---

# Indie Web SaaS Playbook: Design · Build · Operate

A reusable 3-stage playbook for taking an indie Web SaaS from idea to paying customers on **Next.js + Supabase + Stripe/Creem + Vercel + AI**.

Read the bundled references when needed:
- Universal SaaS website anatomy, auth modal, i18n, theme & mobile checklist: [`references/saas-universal-blueprint.md`](references/saas-universal-blueprint.md)
- Battle-tested indie stack, UI, AI Skills/MCP, MoR payments, AI cost control & ops toolbox: [`references/indie-toolkit-stack.md`](references/indie-toolkit-stack.md)
- Global + Chinese promotion & distribution playbook: [`references/saas-promotion-playbook.md`](references/saas-promotion-playbook.md)
- High-impact security, billing, UI & ops pitfalls: [`references/real-world-pitfalls.md`](references/real-world-pitfalls.md)

---

## Stage 1: Big-Picture Design & Positioning (大方向设计)

Get these 5 decisions right *before* writing feature code — they determine whether users stay and pay.

1. **Avoid the "empty tool" cold-start trap**:
   - Pair a **Zero-Cold-Start Front Door** (curated profitable database, real case studies, leaderboards, calculators, or free templates with 0 logins that rank on SEO) with a **High-Retention Back Room** (authenticated Studio, recurring automation, or personalized AI assistant).
2. **Ruthless Navigation Focus (`<= 4` top nav links + 1 CTA)**:
   - Never expose 6+ unrelated links at the top level. Unify browse modes via an in-page segmented switcher (`Projects | Ship Feed | Leaderboard | Makers`) and move secondary tools/legal links into the 4-column footer.
3. **5-Second Value Proposition & Authentic $0-Stage Onboarding**:
   - Hero must immediately answer: *Who is this for? What painful job does it solve? Why trust it?* Include an interactive preview above the fold.
   - Never prefill fake revenue (`$1,200/mo`) or synthetic rising charts for new users. Give pre-revenue `$0` builders an honest **`Building MVP + Early-Access Waitlist`** mode so they can publish and share on Day 1.
4. **Dual-Engine Monetization & Clean Price Anchoring**:
   - **Low-Friction Trial → Annual → Early-Bird Lifetime**: Always keep clear spacing between tiers (e.g., **`$5/mo` low-friction trial** < **`$29/yr` (~52% off)** < **`$39–$49` Early-Bird Lifetime** — never price Yearly equal to Lifetime). Put the low-friction monthly option on every paywall & quota gate.
   - **Instant One-Time Cashflow SKUs** (monetize even at 200 DAU): Self-serve **Above-the-Fold Sponsor Slots (`$19/wk`, `$59/mo`)**, **Listing Boosts (`$29`)**, or **Done-For-You Services (`$39`)**. Place native Sponsor strips near the top of the main directory, never buried at screen 4.
5. **Weekly Retention Flywheel (Avoid "Visit Once & Forget")**:
   - Give users a reason to return every week: public Friday shipping feed + `🔥 Streak` badges, cloud-synced bookmarks/progress (local-first + merged on login), and a **Traffic Source / Referrer Attribution** dashboard proving concrete ROI.

---

## Stage 2: Engineering, UI, Security & Monetization Build (开发与上线)

Ship every new SaaS with production-grade UX, i18n, auth, security, payments, and zero mobile slips from v1:

### 1. Core UX Pillars (Mandatory on Every Web SaaS)
- **Light & Dark Mode (Zero FOUC)**:
  - Support full Light + Dark switching persisted in `localStorage` + `ThemeProvider`.
  - Inject a tiny synchronous `<script>` inside `src/app/layout.tsx` `<head>` to toggle `documentElement.classList` and `style.colorScheme` *before first paint* (eliminates white/black flash).
  - Audit every text/badge/border in Light Mode (`text-zinc-950 dark:text-white`, `text-emerald-700 dark:text-emerald-400`, `text-amber-700 dark:text-amber-300`); never hardcode bare `text-white` on theme-aware surfaces.
- **Multi-Language i18n (At Least `zh` + `en`, Extensible)**:
  - Build SSR cookie + client `I18nProvider` from Day 1 supporting at least Chinese (`zh`) and English (`en`), with a 1-click navbar toggle.
  - Localize nav, CTAs, modals, form validation, API error messages, and AI prompt output languages.
  - Put `whitespace-nowrap shrink-0` on nav links, segmented tabs, filter pills, and buttons; split heading+tabs (Row 1) from filters+search (Row 2) so CJK/English labels never wrap mid-word.
- **Modal-First Multi-Provider Auth (Google + GitHub + Email)**:
  - Open sign-in via a **global Auth Modal** (dispatched via custom event e.g. `app:open-auth`) instead of jarring full-page redirects; keep `/login` only as a direct fallback route.
  - Support **Google OAuth + GitHub OAuth + Email (Magic Link / OTP or Password)** out of the box, auto-filling avatar/name/handle from `user_metadata` on first sign-in.
  - Every auth-gated action (Checkout, AI generate, Save, Submit) must intercept `401` by automatically opening the Auth Modal + showing clear inline feedback — never fail silently.
  - Lazy-load heavy modals (`AuthPanel`, `SubmitModal`) via `next/dynamic(..., { ssr: false })` to keep global First Load JS slim.
- **Small-Screen & Mobile Adaptation (`390px` Baseline)**:
  - Enforce zero horizontal overflow on `390px` mobile (`overflow-x-hidden` on `body`, `min-w-0 flex-1` on `main`).
  - Pair `hidden md:flex` desktop navbars with a complete `md:hidden` mobile drawer + compact top icon triggers (search/agent, theme, language).
  - Constrain all modals (`max-h-[85vh] overflow-y-auto px-3 sm:px-4`), wrap wide tables in `overflow-x-auto`, and keep touch targets `>= 36–44px`.
  - Prefer clean icon-only buttons (`aria-label` + `title`) for unambiguous actions; add short text labels when an icon alone could be ambiguous (e.g., `Contact`, `Share`).

### 2. Complete & Bulletproof Payment Loop
- Wire all 5 pieces in one vertical slice (Stripe primary, Creem/Lemon Squeezy optional MoR):
  1. `POST /api/checkout`: enforce `401` auth for account-bound SKUs (`monthly`, `yearly`, `lifetime`, `boost`) + verify resource ownership (`productId` belongs to `userId`); record `pending` order in Supabase `orders`; fall back to dynamic `price_data` when fixed `STRIPE_PRICE_*` envs aren't set.
  2. `POST /api/webhooks/stripe` (unique endpoint & `STRIPE_WEBHOOK_SECRET` per domain): verify signature, enforce **idempotency** in `fulfillPaidOrder()` (no-op if `orders.status === "paid"`), handle `checkout.session.completed`, `invoice.payment_succeeded`, `invoice.payment_failed`, `customer.subscription.updated`, and `customer.subscription.deleted` (always guard `.neq("plan", "lifetime")`).
  3. `POST /api/billing/portal`: verify an **active default Stripe Billing Portal configuration** exists in live mode (create via API if `configurations.list()` is empty) so users can view invoices, update cards, and cancel at period end.
  4. **Account Deletion & Data Export (`/api/account/delete`, `/api/account/export`)**: cancel all active/trialing/past_due Stripe subscriptions *before* deleting user rows to prevent zombie recurring charges; offer 1-click JSON export.
  5. **Real Custom Domain Routing**: if advertising custom domains in Pro, wire Host-based `NextResponse.rewrite` in `middleware.ts` gated to `pro | lifetime` plans.

### 3. Security, Data Integrity & AI Cost-Control Guardrails
- **Server-Side Paywalls Only**: truncate/redact paid content in Server Components or API routes before serialization — never ship full paid text hidden only by CSS `blur()`.
- **Fail-Closed Cron & Admin Auth**: require `CRON_SECRET` bearer token or admin session (`ADMIN_EMAILS`); never trust spoofable `x-vercel-cron` headers when `CRON_SECRET` is unset.
- **Non-Destructive Writes**: never overwrite child tables with `DELETE all + INSERT` (use UUID-preserving `upsert` + selective delete of removed IDs so metadata/boosts survive errors).
- **Tamper-Proof Verification & Dynamic OG/Badges**: reject test API keys (`rk_test_`), convert multi-currency & zero-decimal currencies (JPY/KRW) to USD, persist verified metrics server-side via service role, and read authoritative DB data in `/api/og/*`, `/api/badge/*`, and `/api/widget/*` (never allow `?verified=true` or `?mrr=` URL spoofing).
- **AI Agent Funnel & Cost Control**: give guests **1–2 free trial queries** (IP-hashed daily cap) to prove value before signup, free signed-in users a daily cap (e.g., 10/day), and Pro unlimited with a fair-use soft cap (e.g., 100/day). Support multi-turn history + signed-in user context + strict domain guardrails (refuse off-topic without deducting quota).
- **Zero-DDL Agile Persistence**: for secondary JSON state (waitlists, deal alerts, bookmarks, AES-256-GCM encrypted read-only key vault), Supabase Private Storage JSON buckets deploy cleanly with zero manual SQL bottlenecks.

### 4. Mandatory Trust, SEO & Bundle Hygiene
- Ship `/privacy`, `/terms`, `/refund` (**7-Day Money-Back Guarantee**), and real `support@` email in a **4-column SaaS Footer**.
- Ship `opengraph-image.tsx`, dynamic `/api/og/*` PNGs, branded `not-found.tsx`, `sitemap.ts` (real public pages only — exclude `/dashboard` and `/login`), `robots.ts` (disallow `/dashboard`, `/login`, `/auth/`, `/api/admin/`, `/api/account/`, `/api/ai/`, `/api/checkout`), `canonical` + `noindex` on empty/unclaimed routes, and JSON-LD (`WebSite`, `Article`, `Person`/`Product`).
- Never bundle large static markdown/guide bodies into client overview routes — split a `<1KB` slug index map for client links.
- Ship an **Owned Audience Capture** (`NewsletterCard` + Resend welcome email + unsubscribe link) on homepage and content pages.

### 5. 10-Point Pre-Launch Red-Line QA Gate (上线前红线体检)
Run `npm run build` (zero TS/lint errors), unset local proxies before `git push` & `npx --yes vercel@latest deploy --prod --yes` (mandatory redeploy after adding any Vercel env var), and verify all 10 gates live:
1. **Theme & Contrast**: Light & Dark modes toggle cleanly with zero FOUC flash and zero unreadable text.
2. **Bilingual i18n**: `zh` ↔ `en` switch works end-to-end with zero mid-word wrapping.
3. **Modal Auth & 401**: Google + GitHub + Email modal opens automatically on any `401` gated click.
4. **390px Mobile**: Zero horizontal overflow, working mobile drawer, scrollable modals, `overflow-x-auto` tables.
5. **Stripe Live Loop**: Live Checkout creates real sessions for every SKU, 5-event Webhook rejects bad signatures (`400`), **Billing Portal default config is active**, and `/api/account/delete` cancels active Stripe subscriptions first.
6. **Server-Side Paywall & Cron**: Locked Pro content is truncated server-side; Cron fails closed (`401`) without `CRON_SECRET`.
7. **Honest Data & OG/Badges**: No fake `$1,200` defaults or synthetic curves; dynamic OG PNGs & SVG badges read authoritative DB rows and block `?verified=true` spoofing.
8. **AI Funnel & Cost Cap**: Guest gets 1–2 free trial queries, off-topic refused with 0 deduction, daily limits enforced.
9. **SEO & Privacy**: `sitemap.xml` excludes `/dashboard` & `/login`, `robots.txt` blocks private/API routes, empty/unclaimed pages emit `noindex`.
10. **Least-Privilege Secrets**: No plaintext keys in chat/logs; `GITHUB_TOKEN` uses read-only `read:user`; Stripe verification accepts `rk_live_` only.

---

## Stage 3: Promotion, Cold-Start Launch & Continuous Operations (推广与运营)

Code gets you to the starting line; disciplined promotion and operations turn traffic into MRR. For channel-by-channel tactics, copy formulas, and launch waves, read [`references/saas-promotion-playbook.md`](references/saas-promotion-playbook.md).

1. **Day-1 Indexing & Measurement**:
   - Submit `https://yourdomain.com/sitemap.xml` to **Google Search Console** and **Bing Webmaster Tools**.
   - Enable Vercel Analytics / Plausible + first-party referrer tracking so both founder and users see channel attribution.
   - **Owned-Profile & Portfolio Sync**: Add the shipped SaaS to your personal website catalog (dedicated overview + live link), bilingual GitHub Profile README (`README.md` + `README.zh-CN.md` + bio, preserving auto-stats anchors), and X bio/pinned post so every profile visit compounds into product traffic.
2. **Dual-Track Launch Week Promotion (0 → 100 Seed Users)**:
   - **Chinese channels**: V2EX `分享创造` (comment promo codes), 即刻 (`3:4` vertical card + real numbers), 小红书 (Before/After pain cover + pinned comment), 阮一峰周刊 (`ruanyf/weekly` Issue), LINUX DO / 少数派.
   - **Global channels**: X `#buildinpublic` (visual/20s demo + link in first reply for 2–3× reach), Product Hunt (Tue–Thu `00:01 PT`), Hacker News `Show HN` (zero hype), Reddit (`r/SideProject`, `r/SaaS`, niche subs).
   - **Backlink waves**: Submit in 3 waves across 50+ high-DR directories (use a 1-click Quick-Fill Copy Capsule + live DoFollow checker) to push DR 0 → 25+.
   - **Early Social Proof**: Seed 5–10 friendly users for real quotes (avatar + handle + outcome) above Pricing CTAs alongside an early promo code (`LAUNCH50`).
3. **AI Content-to-Traffic Flywheel & Engineering-as-Marketing**:
   - **Automated daily curation + quality monitoring**: Schedule daily AI curation (with strict monetization/quality filters + dedup) and repurpose into X, Xiaohongshu, Jike, and V2EX.
   - **Free mini-tool & watermark loops**: Ship 1 zero-login adjacent utility targeting search intent, and put tasteful clickable brand attribution on free exported posters, SVG trust badges, and embedded widgets.
4. **Email Lifecycle, Creators & Affiliates (100 → 1,000+ Users)**:
   - Wire Resend to `/api/newsletter`: immediate **Welcome Email** (top 3 resources) + **Weekly Briefing** (80% pure value, 20% soft Pro/Sponsor CTA) + automated payment receipts & inquiry alerts.
   - Offer 30%–50% affiliate rev-share, seed free Pro accounts to 10–20 niche creators, and swap newsletter mentions before buying ads.
5. **Weekly Operating Metrics (Keep It Simple)**:
   - Track 5 numbers every Friday: **Unique Visitors** → **Email Subscribers** → **Signups / Active Studios** → **Checkout Initiated** → **Paid Revenue (MRR + One-Time)**. Fix the single weakest funnel drop-off each week before building new features.
