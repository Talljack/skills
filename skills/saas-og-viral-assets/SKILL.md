---
name: saas-og-viral-assets
description: >-
  Build self-spreading viral growth artifacts for any Next.js Web SaaS: multi-size dynamic OG/social
  posters via next/og (16:9 X/SEO, 3:4 Xiaohongshu/Jike, 1270x760 Product Hunt, 1:1 square),
  tamper-proof DB-backed SVG trust badges (profile & product-level), and a 1-line Shadow-DOM
  embeddable website widget with ?ref= traffic attribution.
  Use when adding share cards, OG images, README badges, or embeddable widgets to a SaaS.
---

# SaaS Viral OG Posters, SVG Trust Badges & Embed Widgets

Turn every free user into an organic distribution channel with high-craft, tamper-proof visual artifacts.

---

## 1. Multi-Platform Dynamic Posters (`next/og`)
Design once, export for every indie channel:
- **`1200×630` (16:9)**: Default OpenGraph, X (`#buildinpublic`), V2EX, SEO cards.
- **`1080×1350` (3:4)**: Xiaohongshu & Jike vertical feed cards (2× higher mobile screen occupancy).
- **`1270×760`**: Product Hunt gallery launch cards.
- **`1080×1080` (1:1)**: Square social / WeChat Moments cards.

**Satori / `next/og` Pitfalls to Always Avoid**:
- Strip unsupported Unicode emoji or render crisp inline `<svg>` icons instead — raw emojis often render as empty tofu boxes `[]` on Linux/Edge Satori workers!
- Every `<div>` with multiple children MUST declare explicit `display: "flex"`.
- Query authoritative DB data on Node runtime (drop `export const runtime = "edge"` if using Supabase/DB helpers) so real user profiles render accurately and cannot be spoofed via `?mrr=999999&verified=true`.
- Keep tasteful `yourdomain.com` attribution on free exports; hide branding only for Pro/Lifetime.

## 2. Tamper-Proof SVG Trust Shields (`/api/badge/[handle]` & `/api/badge/[handle]/[item]`)
- Always fetch authoritative data from DB/storage — never trust query params for revenue or verification state.
- **Visual Trust Separation**:
  - **API-Verified**: Emerald accent (`#10B981`), emerald border (`#065F46`), explicit `✓ $X/mo Verified` label.
  - **Self-Reported**: Neutral zinc (`#71717A`), gray dot (`#A1A1AA`), honest `$X/mo Self-Reported` or `X Shipped` label.
- Escape all dynamic XML strings (`&`, `<`, `>`, `"`) and set `Cache-Control: public, max-age=300, s-maxage=300`.
- Provide 1-click Markdown snippet (`[![Badge](https://.../api/badge/u)](https://.../u?ref=badge)`) for GitHub READMEs.

## 3. 1-Line Shadow-DOM Embeddable Widget (`/api/widget/[handle]`)
- Return `application/javascript` with `Access-Control-Allow-Origin: *` and `Cache-Control: public, max-age=300`.
- Mount inside a **Shadow DOM (`attachShadow({ mode: "open" })`)** so host site CSS never breaks your badge and your CSS never leaks onto the host site.
- Support `?theme=dark|light` and `?position=bottom-right|bottom-left` only (never allow `?mrr=` or `?verified=` overrides), include a subtle dismiss `×` button, and link back with `?ref=widget` so your analytics dashboard proves concrete referral ROI to the maker.
