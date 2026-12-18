---
name: indie-story-curator
description: >-
  Discover, verify, and synthesize real profitable indie hacker projects and founder growth stories
  from Show HN, Reddit (r/SaaS, r/SideProject, r/indiehackers), X (#buildinpublic), TrustMRR,
  Starter Story, V2EX, and Jike into structured bilingual (zh/en) teardowns.
  Use when asked to "collect indie stories", "curate profitable micro-SaaS projects", "find real
  making-money iOS/AI indie cases", "daily story curation", "搜集独立开发者故事", "抓取赚钱项目",
  or "拆解独立开发案例". Pairs cleanly with `indie-content-repurposer` for multi-platform distribution.
---

# Indie Story Curator (盈利项目与创始人故事采编技能)

An atomic 4-step pipeline for turning raw public indie launches and revenue disclosures into **verified, zero-hallucination, bilingual founder teardowns** ready for any SaaS directory, blog, or newsletter (such as `indiehackers.cv`).

---

## Step 1: Multi-Source Discovery (定向寻源)

Prioritize primary founder-authored sources over recycled aggregator blogs:
- **Global**: Hacker News (`Show HN` with `points >= 15`), Reddit (`r/SaaS`, `r/SideProject`, `r/indiehackers` with concrete revenue/launch numbers), X (`#buildinpublic`, `"$k MRR"`, `"crossed $"`), TrustMRR, Indie Hackers, Product Hunt.
- **Chinese**: V2EX (`/go/create` 分享创造), 即刻 (独立开发者 / 出海圈), 小红书 (真实复盘贴).

Filter queries by user's target niche if specified (e.g., `iOS App`, `AI Wrapper`, `Chrome Extension`, `Micro-SaaS`, `Developer Tool`).

---

## Step 2: Monetization & Truth Verification Gate (商业化真伪核验)

**Never publish a pure free toy, vaporware landing page, or fabricated MRR.** Every candidate MUST pass:
1. **Live Website Check**: Fetch the product's real website (reject dead links, parked domains, or pure GitHub repos with no commercial product).
2. **Commercial Signal Detection** (require `>= 1` real signal on the product's own site — **NEVER** count GitHub's own `/pricing` navbar link as a product pricing page!):
   - Dedicated `/pricing` page
   - Explicit public price (`$X/mo`, `$X/yr`, `$X lifetime`, `one-time`)
   - Commercial CTA (`Start free trial`, `Upgrade to Pro`, `Buy now`, `Subscribe`)
   - Payment gateway evidence (`Stripe`, `Creem`, `Paddle`, `Lemon Squeezy`, `Polar`, `Gumroad`, `App Store IAP`)
3. **Strict Revenue Honesty**:
   - Only cite an exact MRR/ARR figure if the founder publicly stated it (e.g. X post, TrustMRR, Indie Hackers, Show HN thread).
   - If monetized with no disclosed MRR, set `totalMrr: 0` and label honestly as `Early Revenue` / `Verified Commercial` — **never invent a number**.
4. **Deduplication**: Normalize canonical domain (`strip www. & trailing slash`) and slug against existing database entries before writing.

---

## Step 3: Structured Bilingual Teardown Format (双语深度拆解模板)

Produce concise, zero-fluff, actionable bilingual (`zh` + `en`) JSON with this exact anatomy:
- **Reproducibility & Anti-Translationese Gate**:
  - Prioritize **proven profitable / disclosed-MRR / paying-customer** cases over unpriced Day-1 launches.
  - Every `growthPlaybook` & `beginnerTakeaways` item MUST be a concrete tactic an ordinary solo dev can copy — **never** write uncopyable filler like "leverage YC / BigTech founder network".
  - Keep standard industry terms in English in Chinese copy (`AI Agent` not `AI 代理`, `SaaS`, `MRR`, `SEO`); translate `multiplayer` as `多人协作` (never `多玩家`).
- **`maker`**: `username` (slug), `name`, `tagline` (`zh`/`en`), `website`, `xHandle` / `githubHandle`, `techStack[]`, `totalMrr` (0 if undisclosed).
- **`product`**: `name`, `url`, `tagline` (`zh`/`en`), `status` (`active` | `acquired`), `mrr`, `launchedYear`.
- **`story`**:
  - `slug`: `<maker>-<product>-<angle>` (lowercase hyphenated)
  - `category`: `solo_millionaire` | `ai_pivot` | `ship_fast` | `seo_growth` | `micro_saas_exit`
  - `headline` (`zh`/`en`): Concrete outcome + mechanism (no clickbait adjectives)
  - `summary` (`zh`/`en`): 2 crisp sentences covering what it does + why users pay
  - `keyMetrics`: 3 real metrics (`MRR / Pricing`, `Team Size`, `Primary Channel`)
  - `howFirstDollar` (`zh`/`en`): Exactly how the founder got their first 1–10 paying customers
  - `growthPlaybook`: 3–4 concrete, reproducible steps (specific subreddit, SEO pattern, pricing tweak, distribution loop)
  - `beginnerTakeaways`: 3 immediately executable actions a solo dev can copy this week
  - `featuredQuote` (`zh`/`en`): Grounded insight from the founder (never fake a direct quote if none exists; frame as core lesson)

---

## Step 4: Publish & Hand Off (入库与下游联动)

- **Automated Cron / API**: Insert into Supabase `curated_stories` (or `POST /api/admin/stories` with admin session / `CRON_SECRET`), revalidating `/stories`, `/`, and `/sitemap.xml`.
- **Quality Spot-Check**: Verify the published story URL returns `HTTP 200`, has zero broken links, and has clean Chinese & English copy.
- **Production Guardrails (Cron / Tavily)**:
  - **Real Product Homepage URL**: When a candidate comes from an interview aggregator (`indiehackers.com`, `starterstory.com`, `failory.com`), extract and persist the founder's actual product domain in `website` / `products[0].url` (never store the interview URL), and deduplicate on both the interview path and the resolved product domain.
  - **Pre-LLM Roundup Filter**: Drop listicles and weekly digests (`this week in`, `weekly roundup/digest`, `newsletter`, `/ideas/`, `/blog/`, `/cemetery`) before calling the LLM, and evaluate top 6 candidates across 3 parallel rotated queries.
  - **Silent-by-Default Cron**: Never spam admin emails on routine cron runs; gate report/alert emails behind an explicit `?notify=1` flag.
- **Next Step**: Hand the verified story directly to **`indie-content-repurposer`** to generate native X, Xiaohongshu, Jike, and V2EX distribution posts.
