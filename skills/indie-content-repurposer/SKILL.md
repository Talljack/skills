---
name: indie-content-repurposer
description: >-
  Repurpose a single indie hacker story, product launch, milestone, or curated tool into native,
  human-sounding, zero-AI-cliché distribution posts for 4 platforms: X (#buildinpublic),
  Xiaohongshu (小红书), Jike (即刻), and V2EX (分享创造), plus optional Product Hunt / Show HN.
  Use when asked to "write launch posts", "turn this story/tool into social posts", "写推广文案",
  "一鱼四吃", "发小红书/即刻/V2EX/X", or after running `indie-story-curator` / `indie-toolkit-curator`.
---

# Indie Content Repurposer (一鱼四吃：4 平台原生宣发改写技能)

Turn **1 verified indie story, product update, or curated tool** into **4 platform-native posts** that actually get clicks and replies — with zero "AI translationese" or corporate fluff.

---

## Global Anti-AI-Slop Rules (去 AI 味铁律)

Before outputting any platform post, strip every single AI tell:
- **Forbidden Chinese clichés**: `不仅…而且…`、`总而言之`、`赋能`、`生态`、`闭环`、`颠覆`、`重塑`、`值得一提的是`、`一款革命性的`.
- **Forbidden English clichés**: `game-changer`, `revolutionize`, `delve`, `tapestry`, `unlock the power of`, `in today's fast-paced world`, `elevate your workflow`.
- **Lead with concrete proof**: Real numbers (`$3.2k MRR`, `48h MVP`, `757 commits`, `200ms`), exact pain points, and honest trade-offs beat adjectives every time.

---

## Platform-Native Output Formats (4 平台硬规范)

### 1. X / Twitter (`#buildinpublic` · English)
- **Structure**: 2–3 short tweets (Thread) OR 1 punchy single post (`<= 270 chars`).
- **Hook**: Start with the sharpest concrete result or counter-intuitive lesson.
- **Reach Rule**: **Never put the clickable URL in Tweet #1** (algorithm penalizes outbound links). Put the link + CTA in **Reply #1** (`Full breakdown + verified numbers here → <URL>`).
- **Visual Pairing**: Pair with a `16:9` (`1200×630`) high-contrast dark card or 15s demo clip.

### 2. 小红书 (Xiaohongshu · Chinese)
- **Cover Title (`<= 18 chars`)**: Sharp "Before vs After" or concrete number pain hook (e.g., `1个人做的工具，月入$4000怎么做到的？` / `独立开发别再瞎投导航站了`).
- **Body (`150–260 chars`)**: Scannable 3-point takeaway with natural spacing and restrained emojis (`1–2` per line max).
- **Link Rule**: **NEVER paste raw clickable URLs in the post body** (triggers throttling/ban). Guide readers to check the **pinned comment** or search the domain name cleanly.
- **Visual Pairing**: `3:4` (`1080×1350`) vertical poster card.

### 3. 即刻 (Jike · Chinese)
- **Tone**: Conversational, grounded founder-to-founder diary — like talking to a peer over coffee.
- **Body (`120–200 chars`)**: What happened this week / what surprised you + 2–3 bullet numbers + direct clickable link + `#独立开发者 #BuildInPublic`.
- **Visual Pairing**: Clean `3:4` vertical card or real product screenshot.

### 4. V2EX (`分享创造` · Chinese)
- **Tone**: Humble, factual engineer voice. Zero marketing hype — V2EX readers spot hype instantly and roast it.
- **Structure**:
  1. **Title**: Plain problem + product name + honest hook (e.g., `做了一个给独立开发者核验真实 MRR 和找盈利项目的站，欢迎 V 友拍砖`).
  2. **Body**: Why this annoyed you → Tech stack & honest engineering trade-offs → Live link (must work with zero login friction!) → **Comment perk** (e.g., `评论区随机抽 10 位 V 友送 Pro 兑换码`).

---

## Optional Add-Ons (When Launching a New Product)
- **Product Hunt**: Tagline strictly `<= 60 chars` + authentic Maker First Comment (`Problem → How I built it → Honest limitations → Ask for feedback`).
- **Hacker News (`Show HN`)**: Plain factual title (`Show HN: <Name> – <what it does>`) + technical architecture comment explaining stack, edge cases, and what's missing.
