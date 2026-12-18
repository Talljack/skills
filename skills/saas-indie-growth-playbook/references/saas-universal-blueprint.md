# Universal Mature SaaS Website Blueprint

A reusable checklist of core pages, UX foundations, conversion blocks, marketing mechanics, and trust signals shared by top-performing indie & B2B SaaS websites (Starter Story, IndiePage, TrustMRR, ShipFast, Linear, Vercel).

## 1. Cross-Cutting UX Foundations (Ship in Every Project)

| Pillar | Implementation Standard | Acceptance Check |
| :--- | :--- | :--- |
| **Light & Dark Theme** | `ThemeProvider` + `localStorage` persistence + synchronous inline `<script>` in `layout.tsx` `<head>` setting `.dark` class and `style.colorScheme` before first paint. | Zero dark-to-light FOUC on hard refresh; every text, pill, badge, input, and border passes contrast in **both** Light and Dark modes (`text-zinc-950 dark:text-white`, `text-emerald-700 dark:text-emerald-400`, `text-amber-700 dark:text-amber-300`). |
| **Multi-Language (`zh` + `en`+)** | Server-read locale cookie + client `I18nProvider` with 1-click navbar toggle; localized dictionaries, error messages, email templates, and AI prompt output language. | Switching `zh ↔ en` updates UI immediately without layout breakage; all nav/tab/pill labels carry `whitespace-nowrap shrink-0`. |
| **Modal-First Auth** | Global `AuthPanel` modal triggered via custom event (`app:open-auth`) + `/login` fallback route. Supports **Google OAuth + GitHub OAuth + Email (Magic Link / OTP / Password)**. Lazy-loaded via `next/dynamic(..., { ssr: false })`. | Clicking any auth-gated button (checkout, AI, save, submit) when logged out opens the modal cleanly instead of failing silently; OAuth auto-fills avatar/name/handle on first sign-in. |
| **Mobile & Small Screen (`390px`)** | `overflow-x-hidden` on `body`, `min-w-0 flex-1` on `main`; `md:hidden` mobile drawer + compact top icon triggers; `max-h-[85vh] overflow-y-auto` on all modals; `overflow-x-auto` on tables; `>= 36–44px` touch targets. | Zero horizontal scrollbar at `390×844` across homepage, detail pages, modals, pricing, and dashboard. |
| **Global `⌘K` Command + AI** | `⌘K` modal combining instant site search + domain-scoped AI Assistant (1–2 free guest trial queries → signed-in daily cap → Pro unlimited, multi-turn memory, signed-in user context). | Accessible from desktop shortcut & mobile header icon; off-topic prompts politely refused with 0 quota deducted. |

## 2. High-Converting Homepage Anatomy (Top to Bottom)

| Section | Purpose | Must-Have Elements |
| :--- | :--- | :--- |
| **1. Sticky Navbar** | Instant clarity & action | Brand mark, **3–4 concise nav links max** (`whitespace-nowrap`), compact icon triggers (Search/`⌘K`, Language, Theme), 1 high-contrast primary CTA (`Start Free` / `Studio`), **working mobile drawer (`< md`)**. |
| **2. Hero Above the Fold** | 5-second positioning | Credibility pill badge, sharp 2-line headline (problem/outcome), 1–2 sentence subtitle, low-friction interactive CTA (e.g., claim handle / try tool) + 2–3 balanced quick-jump pills, live visual product preview on right, 3 real stats underneath. |
| **3. Core Value Showcase + Native Sponsor Strip** | Zero-signup proof & prime monetization | Interactive directory/feed with segmented view switcher (`Projects | Ship Feed | Leaderboard | Makers`), compact **above-the-fold native Sponsor strip**, verified-only & saved-bookmarks filters. Split heading+switcher (Row 1) from filters+search (Row 2). |
| **4. Deep Content / Use Cases** | SEO & trust depth | 2–4 flagship case studies, templates, or concrete examples linking into dedicated SEO detail pages (with server-side truncated Pro previews). |
| **5. Owned Traffic Capture** | Convert the 95% who don't buy on Visit #1 | High-value **Newsletter / Free Briefing / Resource Box** (`email` input + 1 button + "Zero spam, unsubscribe anytime"). |
| **6. How It Works & Retention Loop** | Clear path to activation | 3-step visual workflow (`1. Setup -> 2. Automate -> 3. Grow/Earn`) + `$0`-friendly `Building MVP / Waitlist` entry point. |
| **7. Social Proof & FAQ** | Kill last-mile objections | Real user quotes (avatar + handle + specific outcome) and 3–5 objection-busting FAQs (security, `$0` stage suitability, refund/cancellation). |
| **8. 4-Column SaaS Footer** | Trust & crawlability | Col 1: Brand + 1-line mission + disclaimer; Col 2: Product links; Col 3: Growth/Free Tools; Col 4: Legal (`/privacy`, `/terms`, `/refund`) + real support email (`support@...`). |

## 3. Mandatory SaaS Pages & Routes (Ship Every Time)

- **`/pricing`**:
  - Monthly (`$5–$9/mo`) vs Yearly (`$29–$59/yr`, save 45–52%) toggle + Early-Bird Lifetime (`$39–$79`) clearly anchored *above* Yearly.
  - Visually elevate the recommended plan (border glow + `Most Popular` badge).
  - Include one-time add-ons/services below subscriptions when applicable.
  - Trust strip below cards: Read-only security, Privacy-first, **7-Day Money-Back Guarantee**.
  - Pricing FAQ answering billing, security, and cancellation questions.
- **`/privacy`**, **`/terms`**, **`/refund`**:
  - Required by Stripe underwriting, Google OAuth verification, and overseas B2B buyers.
  - Explicitly state API key handling, Stripe processing, 7-day refund email, and self-serve account deletion + data export.
- **`/dashboard` (Studio) + Account Settings**:
  - Beginner onboarding checklist with live completion progress.
  - Referrer traffic attribution & product click ROI analytics.
  - 1-click Stripe Customer Billing Portal, JSON data export (`/api/account/export`), and safe account deletion (`/api/account/delete` canceling active Stripe subscriptions first).
- **`/login` & `/auth/callback`**:
  - Supports Google OAuth + GitHub OAuth + Email Magic Link/OTP; complements the global Auth Modal.
- **`/not-found.tsx`**:
  - Branded 404 with 3 quick links back to core sections (never raw framework 404).
- **Dynamic OpenGraph & SEO files**:
  - `src/app/opengraph-image.tsx` (`1200×630` branded default share card).
  - Authoritative DB-backed `/api/og/...` cards & `/api/badge/...` SVG shields (visually distinguishing `✓ Verified` vs `Self-Reported`, blocking URL spoofing).
  - `src/app/sitemap.ts` (exclude `/dashboard` & private routes; include real user/entity routes) + `src/app/robots.ts` (disallow private & sensitive API paths).
  - `canonical` + `noindex` on empty/unclaimed pages; JSON-LD `<script type="application/ld+json">` (`WebSite` in root layout, `Article` / `Product` / `Person` on detail pages).

## 4. Marketing & Distribution Engines Built Into the Product

1. **Programmatic / Curated SEO Pages**:
   - Real data pages (projects, founder teardowns, 1-to-1 SSG lessons/guides, comparisons) with unique `<title>`, `<meta description>`, and `og:image`.
2. **Email Lifecycle (Resend / Loops)**:
   - Welcome email immediately on newsletter subscribe (with unsubscribe link).
   - Weekly automated digest / Friday recap keeping your domain top-of-mind.
   - Automated payment receipt + direct inquiry alert emails.
3. **Built-In Viral Artifacts ("Powered By" Loops)**:
   - Shareable PNG posters (`16:9` for X/V2EX + `3:4` for Xiaohongshu/Jike + `1270×760` for PH) with tasteful brand watermark on free tier.
   - 1-line embeddable SVG README badge (profile + product-level) and Shadow-DOM website widget with `?ref=badge` / `?ref=widget` attribution.
4. **Analytics & Attribution**:
   - Privacy-friendly traffic analytics (Vercel Analytics / Plausible) + first-party `profile_events` tracking `referrer` and outbound product clicks.
5. **Founder-Operated & Automated Content Pipeline**:
   - Scheduled daily AI curation (strictly gated by `CRON_SECRET` / `ADMIN_EMAILS`, monetization quality filters, and URL dedup) + built-in Admin Curator tab for 1-click publishing.
