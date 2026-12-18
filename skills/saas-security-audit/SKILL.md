---
name: saas-security-audit
description: >-
  Run a comprehensive pre-launch security, billing, data-integrity, AI cost-control, SEO, and
  390px mobile / Light-Dark UX red-line audit on any Next.js + Supabase + Vercel Web SaaS.
  Use before launching a new SaaS, after major feature batches, or when asked to "audit my SaaS",
  "check for security/payment bugs", or "上线前体检".
---

# SaaS Pre-Launch Security & Red-Line Audit (上线前红线体检)

Audit any Web SaaS across **6 high-risk surfaces** and verify every fix with live HTTP evidence before declaring ready.

---

## 1. Auth, Paywall & Route Access Control
- **Server-Side Paywall Truncation**: Paid stories, templates, or reports MUST be truncated/redacted in Server Components or API routes before serialization — never ship full paid text hidden only by CSS `blur()`.
- **No Static Caching of Auth-Gated SEO Pages**: Any page that conditionally unlocks content for Pro users (`getViewerPlan()`) MUST set `export const dynamic = "force-dynamic"` (and NOT `generateStaticParams`), or signed-in Pro users will receive cached guest-locked HTML.
- **Fail-Closed Crons & Admin**: Cron routes must return `401` when `CRON_SECRET` is missing or mismatched — never trust spoofable `x-vercel-cron` headers. Admin routes must verify `ADMIN_EMAILS` server-side.

## 2. Billing & Data Integrity
- **Checkout Auth & Ownership**: Account-bound SKUs require `401` auth + ownership check; webhooks are idempotent; `/api/account/delete` cancels active Stripe subscriptions first.
- **Non-Destructive Writes**: Never save child tables via `DELETE all + INSERT`; use UUID-preserving `upsert` + selective deletion of removed IDs.
- **No Fake Defaults**: Never seed `$1,200/mo` mock MRR, synthetic growth curves, or hardcoded profit margins — default to `$0` / `—` / `Under NDA`.

## 3. Verification, SSRF & Anti-Spoofing
- **Revenue Verification**: Reject test keys (`rk_test_`), convert multi-currency & zero-decimal currencies (JPY/KRW/VND) to USD, and write verified metrics server-side via service role.
- **Authoritative OG / Badges / Widgets**: Query real DB rows in `/api/og/*`, `/api/badge/*`, `/api/widget/*` — block `?verified=true` or `?mrr=999999` URL spoofing.
- **Safe External Fetches**: Validate public HTTPS URLs (block `localhost`, `127.0.0.1`, `10.*`, `192.168.*`, `169.254.*`, `172.16–31.*`, `.local`) and use `redirect: "manual"` on domain-claim checks.

## 4. AI Cost Control & Guardrails
- **Tiered Quota Funnel**: Guest 1–2 IP-hashed free trials (or auth required on heavy generators) → Free daily cap → Pro fair-use soft cap.
- **Domain Guardrail**: Prompt LLM to return `{ inScope: false }` on off-topic queries and skip quota deduction; cap input length (`<= 400` chars) and `max_tokens`.

## 5. UX, Theme, Mobile & Bundle Hygiene
- **Zero-FOUC Theme**: Synchronous `<script>` in `layout.tsx` `<head>` syncing `localStorage` theme + `style.colorScheme`; check Light Mode contrast (`text-zinc-950 dark:text-white`).
- **390px Mobile**: `overflow-x-hidden` on `body`, `min-w-0 flex-1` on `main`, working `md:hidden` drawer, `max-h-[85vh] overflow-y-auto` modals, `overflow-x-auto` tables.
- **Bundle Slimming**: Extract `<1KB` slug maps instead of importing 100KB+ content arrays into client pages; `next/dynamic(..., { ssr: false })` heavy modals.

## 6. SEO, Privacy & Live Verification Commands
- Verify live via `curl` (with local proxies unset):
  - `POST /api/checkout` (unauth) → `401`
  - `GET /api/cron/*` (unauth) → `401`
  - Locked Pro page HTML → contains redacted placeholder, zero full paid text
  - `GET /api/badge/<user>?mrr=999999&verified=true` → ignores spoofed params
  - `GET /robots.txt` → disallows `/dashboard`, `/login`, `/api/admin/`, `/api/account/`, `/api/checkout`
  - `GET /sitemap.xml` → excludes `/dashboard`, includes real public pages
  - Empty/unclaimed dynamic route → emits `<meta name="robots" content="noindex" />`
  - `git ls-files .env.local` → `0`
