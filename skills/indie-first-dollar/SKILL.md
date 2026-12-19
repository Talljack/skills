---
name: indie-first-dollar
description: $0 to $1 indie hacker launch & conversion workflow powered by indiehackers.cv — 5-second landing page roast via live API or local code, direct Hero rewrite, pre-launch SEO/legal red-line check, and 6-platform anti-ban launch copy (V2EX, Jike, Xiaohongshu, X, Show HN, Reddit).
---

# Indie First Dollar (`indie-first-dollar`)

Turn a finished side project into its first paying customers (`$0 -> $1,000 MRR`) directly inside Claude Code, Cursor, or Codex — backed by [indiehackers.cv](https://indiehackers.cv).

## Core Philosophy
- **Fix conversion before driving traffic**: Sending 500 visitors to a vague Hero wastes your launch spike.
- **Edit code, don't just lecture**: After diagnosing the landing page, offer to apply the winning Hero & trust-signal edits directly in the user's repo.
- **Zero AI marketing slop**: Never use "revolutionary", "game-changer", "all-in-one AI-powered", or spammy emoji walls.

---

## Workflow (Run the steps the user needs, or all 3 in order)

### Step 1: 5-Second Landing Page Roast & Hero Rewrite

1. **If the user gives a live URL**, call the live indiehackers.cv Page Roast API (free 1/day without login):
   ```bash
   curl -sS -X POST "https://indiehackers.cv/api/launch/roast" \
     -H "Content-Type: application/json" \
     -d '{"url":"https://YOUR_DOMAIN.com","locale":"zh"}'
   ```
   *(Use `"locale":"en"` for English output. If rate-limited, fall back to inspecting local source files below and remind the user they get 3/day free signed in at `https://indiehackers.cv/launch?tab=roast`.)*

2. **If auditing local code** (Next.js `src/app/page.tsx`, `index.html`, or landing component):
   Read the Hero, Pricing, and Footer sections and score strictly (`0–100`):
   - **5-Second Clarity Test**: Can a cold stranger tell `[Who it's for] + [Pain solved] + [Concrete outcome]` in 5 seconds?
   - **5 Conversion Signals** (mark `✓` or `✕`):
     1. Clear Pricing visible (or clear free-tier boundary)
     2. Visual Demo (real screenshot / GIF / interactive preview)
     3. Social Proof (real users, GitHub stars, testimonials, or verified MRR)
     4. Risk Reversal (refund policy / no credit card required microcopy)
     5. FAQ addressing top 3 buyer objections
   - **Cold-Start Pricing Check**: Flag `$5/mo` underpricing traps or missing annual / early-bird lifetime anchors.

3. **Output & Direct Code Fix**:
   - Give **1 blunt verdict sentence** + **3 concrete Hero rewrites** (Pain-First / Outcome-Quantified / Niche ICP) + **Top 3 30-minute fixes**.
   - Ask the user which rewrite they want and **apply the edit directly to their landing page file**.

---

### Step 2: Pre-Launch Red-Line Scan (2-Minute Repo Check)

Inspect the current repo and report `PASS` / `MISSING` for each item:
- [ ] `metadata` / `<title>` + `<meta name="description">` + `og:image` (`1200x630`) — zero placeholder text
- [ ] `/robots.txt` and `/sitemap.xml` present (remind to submit to Google Search Console on Day 1)
- [ ] Legal & payment review pages: `/privacy`, `/terms`, `/refund` (required by Stripe / Creem / Paddle / App Store)
- [ ] Mobile `390px` sanity check: no hardcoded wide containers causing horizontal overflow
- [ ] Auth / API protection: no exposed secret keys, server-side quota enforcement on any AI endpoint

Offer to scaffold any missing item immediately.

---

### Step 3: 6-Platform Anti-Ban Launch Copy Pack

Read `README.md`, `package.json`, and the landing page Hero/Pricing to understand the real product — **never ask the user to fill out a long form**. Generate native, human-sounding posts tailored to each platform's real rules:

1. **V2EX (`/go/create` 分享创造)**:
   - Plain founder voice: real pain point -> what you built -> live no-login link -> tech stack -> comment perk (e.g. giveaway 10–20 Pro codes or offer to review commenters' links).
2. **X (`#buildinpublic`)**:
   - Crisp 110–160 chars (CN) or <240 chars (EN), **zero emoji spam**, lead with a concrete number or before/after insight + suggest 1 real screenshot/GIF. Put secondary details in Reply #1.
3. **即刻 (Jike)**:
   - Conversational behind-the-scenes build log ("why I built this / what broke / real numbers so far"), zero hard-sell tone.
4. **小红书 (Xiaohongshu)**:
   - Pain-point title + 4-card outline. **Never put external URLs or QR codes in the post body** (prevents throttling); guide readers to search the product name in comments.
5. **Show HN**:
   - Purely factual title: `Show HN: [Name] – [plain description without buzzwords]`.
   - Maker first comment covering architecture trade-offs, why existing tools didn't fit, and asking for honest technical critique.
6. **Reddit (`r/SideProject` / `r/SaaS`)**:
   - Value-first or roast-exchange angle ("I built X to solve Y — drop your link and I'll give feedback too"). Never drop a naked promo link.

---

## Post-Launch Compounding Checklist (Close the Loop on indiehackers.cv)

At the end of the session, hand the founder these 3 concrete next steps:
1. **Submit to 20+ Free High-DR Directories** for baseline Google backlinks: `https://indiehackers.cv/launch?tab=directories`
2. **Study `<$2k/mo` Starter Cases** matching their acquisition channel (SEO / X / PH / Ecosystem / ASO): `https://indiehackers.cv`
3. **Claim a Verified Proof-of-Work CV & Live README Badge** once live (works at `$0` too): `https://indiehackers.cv/dashboard`
