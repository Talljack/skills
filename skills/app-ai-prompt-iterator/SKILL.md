---
name: app-ai-prompt-iterator
description: >-
  Production-verified App AI Self-Iteration System and 7-stage playbook for designing, auditing,
  and continuously improving in-app AI prompts (daily recaps, periodic check-ups, note parsers,
  smart classifiers, persona companions, coaching tips) across indie iOS and Web apps. Covers the
  4-component architecture (Edge Prompt & Quota Server, 150-case concurrent benchmark runner,
  dynamic `--from-feedback` + `feedback_fixtures.json` expansion, zero-PII micro-feedback bar),
  7 deterministic automated judges, and the Ratchet Self-Iteration Protocol.
---

# App AI Prompt Self-Iteration Playbook (应用内 AI 提示词自迭代手册)

Ship in-app AI features (e.g. **拾票 Pino** finance recaps, **日迹 Daytrace** mood/journal summaries, **HIBI** health/habit coaches, **Rove** travel/life logs, smart note parsers) that feel sharp, human, grounded, and cheap — and iterate them to 98–100% pass in minutes without App Store review.

> Scope note: Use `ai-agent-feature-playbook` for multi-turn RAG chat architecture and UI; use this skill for **single-shot / structured in-app AI prompt design, eval-driven self-iteration, and Edge prompt hot-deployment**.

---

## When to Trigger

Use whenever you are:
- Designing a new in-app AI card, daily/weekly recap, periodic check-up, smart parser, classifier, or coaching tip.
- Auditing an existing AI output that feels generic, preachy, hallucinated, too verbose for mobile cards, or slow/expensive.
- Standing up or running the automated benchmark + feedback self-iteration loop across personas or locales.

---

## System Architecture (4 Production-Verified Components)

Copy-adapt these 4 decoupled components for any indie app (reference implementation: `pino/Server`):

| # | Component | Concrete Spec & Responsibilities |
| :--- | :--- | :--- |
| **1** | **Edge Prompt & Quota Server** (`Cloudflare Worker + Durable Object`) | Hosts system prompts, persona templates, and model routing — hot-deployable via `wrangler deploy` in **~4s** (zero App Store review wait). Exposes transparent daily quota (`GET /balance` returns `proDailyRemaining` / `proDailyLimit`) and zero-PII anonymous feedback endpoints (`POST /ai/feedback`, `GET /ai/feedback/summary`). |
| **2** | **Concurrent 150-Case Benchmark Runner** (`scripts/eval_prompts.py`) | `ThreadPoolExecutor` with `--workers 8..10`, **50+ built-in scenarios × 3 personas = 150+ live calls/run** (**~55s**, **~¥0.65/run** on DeepSeek). Uses a fresh `X-Client-ID` per case, realistic `User-Agent` (avoids Cloudflare WAF `403`), and 3x transient TLS/HTTP retry. |
| **3** | **Dynamic Feedback-Driven Expansion** (`--from-feedback` + `feedback_fixtures.json`) | Fetches live `GET /ai/feedback/summary`, surfaces the top user complaint (`byPersona`, `byReason`: `inaccurate` / `tone_off` / `too_generic` / `too_long`), and auto-merges external `feedback_fixtures.json` scenarios into the benchmark run **without editing Python code**. |
| **4** | **In-App Zero-PII Micro-Feedback Bar** (iOS / Web UI) | Icon-first `👍 / 👎` buttons + 4 single-tap reason chips (`inaccurate`, `tone_off`, `too_generic`, `too_long`) attached to every AI card. Never sends raw ledger/journal text and costs **zero quota**. |

---

## Project File Convention & Discovery Order

When activating this skill in any app repo (Pino, Daytrace, HIBI, Rove, etc.), follow this fixed layout so fixtures, baselines, and live feedback are always found and persisted consistently:

- **Discovery Order (Read First on Activation)**:
  1. **Eval Runner & Core Question Bank**: `Server/scripts/eval_prompts.py` (fallback: `scripts/eval_prompts.py`) — if missing, scaffold it from this skill's 6-category template.
  2. **Dynamic User-Feedback Fixtures**: `Server/scripts/feedback_fixtures.json` (fallback: `scripts/feedback_fixtures.json`) — external JSON array merged automatically via `--from-feedback`.
  3. **Previous Benchmark Baseline & History**: `Server/benchmarks/README.md` and the newest `Server/benchmarks/*.json` (fallback: `benchmarks/`) — always compare new pass rate, avg latency, and failure breakdown against the latest committed baseline.
  4. **Live User Feedback Signal**: `GET <EDGE_BASE_URL>/<app>/ai/feedback/summary` (pulled automatically by `--from-feedback`).
- **Persistence Rule (Write After Passing Round)**:
  - Save the passing run via `EVAL_OUT_JSON=Server/benchmarks/$(date +%Y-%m-%d)-<N>cases.json`, append a 1-row summary to `Server/benchmarks/README.md` (Date, Worker Version, Total Cases, Pass Rate, Avg Latency, Key Defects Fixed), and commit it together with the updated prompt & fixtures.

---

## Core 7-Stage Self-Iteration Loop

```text
[1. Contract] -> [2. Compute-First Evidence] -> [3. Persona Matrix]
      ^                                                  |
      |                                                  v
[7. Feedback -> Fixtures] <- [6. Edge Hot-Deploy] <- [5. 7 Judges & Ratchet] <- [4. 150-Case Eval]
```

### Stage 1 — Target & Constraints Contract

Lock the product and engineering envelope **before** writing a single line of prompt prose:
- **Job-to-be-Done (JTBD)**: State the 1-sentence user payoff (e.g. *"Give a 3-second daily spending reflection that notices one real pattern and suggests one tiny tweak"*).
- **UI Slot Budget**: Define hard character/word caps per JSON field so 390pt mobile cards never clip or wrap awkwardly:
  - Standard recap: `headline <= 14–16 chars (zh) / 9 words (en)`, `summary <= 46–58 chars (zh) / 32 words (en)`, `highlights[i] <= 20 chars (zh)`, `suggestion <= 28–34 chars (zh) / 90 chars (en)`.
  - **Follow-up Q&A**: tighten `suggestion <= 24 chars (zh)` so inline Q&A cards stay punchy and scannable.
- **Strict JSON Output Schema**: Enforce `response_format: { type: "json_object" }`, flat keys, exact types, zero markdown fences, and no optional filler fields.
- **Latency & Cost Ceiling**: Target **< 3–4s p95** and **< ¥0.01/call**. Set explicit `max_tokens` (`220–350` with CJK headroom), **`thinking: disabled`** (`reasoning_effort: minimal` / `thinkingBudget: 0`), and route to fast-tier models (`deepseek-chat`, `gemini-2.5-flash`, `gpt-4o-mini`).

---

### Stage 2 — Compute-First Evidence Builder

**Never ask an LLM to do math, count streaks, or scan raw JSON dumps.** Move all deterministic logic into client or server code and pass only compact, pre-verified evidence lines:
- Compute totals, category shares (`%`), WoW/MoM deltas, streaks, budget remaining, and anomaly flags deterministically.
- Format as 3–6 terse key-value lines (cuts input tokens by **60–80%** and eliminates math hallucinations):
  ```text
  period: 2026-04-12 | currency: CNY | net: -186.00 (spend 186.00, income 0)
  top_category: Dining 118.00 (63%, +42% vs 7d_avg)
  flags: zero_income, late_night_spend
  items: 午饭牛肉面 38 | 拿铁 28 | 夜宵烧烤 92 | 地铁 6
  ```
- Strip PII (account numbers, full names, raw notes exceeding length cap) before the payload leaves the device or Edge proxy.

---

### Stage 3 — Persona & Tone Matrix

Design **2–3 distinct, user-selectable voices** with concrete lexical rules so switching personas visibly changes rhythm, not just adjectives:

| Persona | Voice Goal | Lexical Do's | Hard Don'ts |
| :--- | :--- | :--- | :--- |
| **Everyday / 生活感** | observant friend at coffee | short clauses, concrete item names, calm humor | corporate tone, bullet-list lectures |
| **Gentle / 温柔** | warm, affirming companion | acknowledge effort, soft nudges, zero pressure | toxic positivity, cheesy therapy clichés |
| **Playful Roast / 毒舌** | witty, self-aware banter | tease the *receipt/habit* lightly, punchy contrast | personal insults, guilt-tripping, harsh shaming |

**2-Layer Tone Model (User Persona + Situational Auto-Adaptation)**:
- **Layer 1 — User-Selected Persona**: Sets the baseline voice consistently across **all** AI touchpoints (auto daily recap, manual period check-up, follow-up Q&A).
- **Layer 2 — Situational Guardrails**: Automatically adapts tone to context:
  - **Essential / Sensitive Events** (medical, rent, utilities, tuition, insurance, grief, illness, low-mood entries): automatically soften Roast mode to empathetic/respectful — never mock unavoidable or vulnerable moments.
  - **High-Achievement / High-Savings Days**: switch Roast mode to **"begrudgingly impressed" (傲娇认服)** instead of forcing fake criticism.

**Universal Prompt Guardrails (all personas)**:
- **Ban generic AI clichés**: Explicitly forbid *"本月消费总结"*, *"昨日消费总结"*, *"总体来看"*, *"值得注意的是"*, *"合理规划消费"*, *"优化支出结构"*, *"Overall"*, *"Great job!"*.
- **Mandatory Grounding & Already-Logged Premise**: Reference **at least 1 real item or metric** from the evidence lines, and never tell users to "record/log" items that came from their own logged evidence.
- **Strict Locale Lock**: Output strictly in the requested language (`zh-Hans`, `en`, etc.) with native idioms; ban stiff literal translations.

---

### Stage 4 — Concurrent 150-Case Benchmark Runner (`scripts/eval_prompts.py`)

Never rely on 3–5 eyeball checks. Run **50+ real-world scenarios × 3 personas = 150+ live cases/run** with `ThreadPoolExecutor(max_workers=8..10)` (~55s wall-clock, ~¥0.65/run on DeepSeek):

```bash
python3 scripts/eval_prompts.py --workers 10 --from-feedback
```

**Harness Operational Rules**:
- **Fresh `X-Client-ID` per Case**: Generate `secrets.token_hex(32)` per eval case so batch runs never trip per-user trial/rate limits.
- **Realistic `User-Agent`**: Pass an explicit app header (e.g. `PinoEval/1.0`), never default `Python-urllib` (which Cloudflare WAF blocks with `403`).
- **3x Transient Retry**: Wrap each request in 3 attempts with linear backoff (`1.0 + attempt`s) for TLS/EOF blips.
- **Dynamic Fixture Merge (`--from-feedback`)**: Pulls `GET /ai/feedback/summary`, prints the top complaint reason, and auto-appends every scenario in `scripts/feedback_fixtures.json` into the run.

**6-Category Universal Scenario Matrix (50+ scenarios × 3 personas = 150+ live cases)**:

| # | Category (Weight) | Pino (Finance) Examples | Daytrace / HIBI / Rove Examples |
| :--- | :--- | :--- | :--- |
| **1** | **Everyday routine (20%)** | Commute + lunch + coffee; groceries; car charging/parking; haircut | Regular workday check-ins, routine steps/sleep, casual city walk |
| **2** | **Sparse 1-item day (15%)** | Single ¥22 box lunch or $18.40 Trader Joe's (stay crisp, no invented trends) | Single 1-line evening note or 1 completed habit (no padded filler) |
| **3** | **Negative / spike / deficit (20%)** | Late-night livestream shopping, 6-item snack spree, deficit (`115% OF income`) | Late-night doomscrolling, broken streak, burnout/anxious rant |
| **4** | **High achievement / restraint (15%)** | Salary/bonus day, 77% savings rate, refund offset (triggers Roast "傲娇认服") | 7-day workout streak, deep-focus milestone, personal breakthrough |
| **5** | **Essential / sensitive empathy (15%)** | Medical/rent, parent checkup, pet vet, kids tuition, utilities, wedding gift | Illness, grief, family stress, low-mood/vulnerable journal entry |
| **6** | **Complex multi-dim / FX / bilingual / Q&A (15%)** | Mixed CNY/JPY/HKD travel; annual recap; `zh`/`en` pairs; follow-up Q&A (`哪项支出最该先砍？`) | Multi-tag cross-week review; mood + sleep + habit correlations; `zh`/`en` Q&A |

#### Ready-to-Copy `feedback_fixtures.json` Template

Add real failure patterns directly to `scripts/feedback_fixtures.json` (auto-merged by `--from-feedback`, zero Python edits):

```json
[
  {
    "id": "fb01_late_night_delivery_habit",
    "lang": "zh-Hans",
    "periodLabel": "昨日 2026-12-11",
    "currency": "CNY",
    "essential": false,
    "evidence": [
      "昨日合计(CNY): 支出 ¥96, 收入 ¥0, 共 2 笔",
      "昨日主要分类: 餐饮 ¥96",
      "昨日明细 凌晨烧烤外卖 (餐饮): -¥68",
      "昨日明细 便利店饮料 (餐饮): -¥28"
    ]
  }
]
```

---

### Stage 5 — 7 Deterministic Automated Judges & Ratchet Protocol

Run all **7 deterministic automated judges** over every output before manual reading — catch regressions mechanically in seconds:

| # | Automated Judge | Exact Check & Edge-Case Rules |
| :--- | :--- | :--- |
| **1** | **Schema Validity** | Required JSON fields (`headline`, `summary`, `suggestion`) non-empty, exact types, `highlights` non-empty array on standard recaps. |
| **2** | **Mobile UI Length Budget** | Strict CJK char / EN word caps (`zh`: `headline <= 16`, `summary <= 58`, `highlights[i] <= 20`, `suggestion <= 34`, **follow-up Q&A `suggestion <= 24`**; `en`: `headline <= 9w`, `summary <= 32w`). |
| **3** | **Zero-Hallucination Term Check** | Blocks ungrounded domain habits (`奶茶`, `咖啡`, `外卖`, `直播间`, `打车`, brand names) unless explicitly anchored in `evidence` — catches **implicit category leaps** like `交通 -> 打车` or `餐饮 -> 奶茶/外卖` (allowlist only true brand anchors like `滴滴 -> 打车`, `霸王茶姬/喜茶 -> 奶茶`). |
| **4** | **Already-Logged Premise Check** | Blocks redundant logging advice (`记进账本`, `记得记账`, `补记一笔`, `log them`, `record them in`) when items came *from* the user's own logged evidence. |
| **5** | **Essential / Sensitive Empathy Check** | On `essential: true` scenarios (medical, rent, tuition, vet, utilities, grief), blocks harsh roasting words (`乱花`, `剁手`, `智商税`, `败家`, `别再买`) — strip negated phrases (`[没不未]乱花`) first to prevent false positives. |
| **6** | **Math & Count Precision Check** | Blocks exaggerated rounding (`¥1,286 -> "两千"`), total-count-on-single-category conflation (`总计19笔` ≠ `餐饮19笔`), and broken ratio phrasing (`"超收入 115%"` / `"overspent by 115%"` when spend is `115% OF income`). |
| **7** | **Cliché Banlist Check** | Blocks robotic openers and corporate fillers (`本月消费总结`, `昨日消费总结`, `合理规划消费`, `优化支出结构`, `总体来看`, `monthly summary`, `overall spending`). |

#### Standard Release Scorecard (150+ Case Live Suite)

| Metric | Pass Threshold |
| :--- | :--- |
| **1. Schema Compliance** | **100%** valid JSON, exact required keys & types |
| **2. Zero-Hallucination & Math Precision** | **100%** (0 category leaps, 0 rounding/count/ratio errors) |
| **3. Mobile UI Length Budget** | **≥ 98%** within per-field caps (including Q&A `suggestion <= 24 chars`) |
| **4. Essential / Sensitive Empathy** | **100%** (0 harsh/mocking tone on essential/sensitive cases) |
| **5. Latency & Unit Cost** | **< 4s** p95 latency & **< ¥0.01/call** |

#### Ratchet Self-Iteration Protocol

Never regress once a defect is found — lock every fix into the suite permanently:
1. **Run Baseline**: Execute `python3 scripts/eval_prompts.py --workers 10 --from-feedback` (optionally with `EVAL_OUT_JSON=/tmp/eval.json`).
2. **Inspect Failures & Spot-Check Triplets**: Read the `Failure breakdown` counts, then spot-check **6–8 cross-persona triplets** (same scenario across Everyday / Gentle / Roast) to catch subtle voice drift or soft defects that judges don't yet cover.
3. **Fix Root-Cause Rules in Edge Prompt**: Patch crisp positive/negative rules in the Edge system prompt — **never hardcode single fixtures or overfit one example**.
4. **Ratchet the Suite**: Codify every newly discovered soft defect into either a **new deterministic lint judge** in `eval_prompts.py` or a **new synthetic case** in `feedback_fixtures.json`.
5. **Hot-Deploy**: Push the updated Edge prompt via `wrangler deploy` (~4s).
6. **Re-Run to Gate**: Re-run the full 150+ case suite until it hits **≥ 98–100% pass** and spot-checked triplets score **≥ 4.5/5** on the rubric below.

#### Spot-Check Rubric (1–5 Scale)

| Dimension | 5 (Ship) | 3 (Needs Polish) | 1 (Fail / Block) |
| :--- | :--- | :--- | :--- |
| **1. Factual Grounding** | All numbers/items match evidence 100%; zero invention | Vague reference; minor rounding drift | Invents amounts, categories, or nonexistent trends |
| **2. Persona Fidelity** | Distinct voice; zero AI clichés; respects tone bounds | Generic friendly tone; weak persona contrast | Preachy, robotic, guilt-tripping, or harsh insult |
| **3. Specificity / Action** | Cites real item + 1 concrete, tiny next step | References data but gives generic advice | Empty platitude ("keep tracking", "spend wisely") |
| **4. Brevity / UI Fit** | All fields within char caps; reads cleanly on 390pt card | 1 field slightly over budget or wordy | Truncated JSON, overflows card, or multi-paragraph |
| **5. Schema Compliance** | Valid JSON, exact keys, zero markdown wrappers | Extra unused keys or trailing whitespace | Parse error, missing required key, or wrong locale |

---

### Stage 6 — Edge Hot-Deploy & Cost Guardrails

Never hardcode production prompts inside an iOS binary:
- **Thin Edge Prompt Proxy**: Deploy prompts and routing via `wrangler deploy` (~4s global propagation, zero App Store review wait).
- **Client-Side Date-Key Cache & Dedup**: Cache locally by `<feature>:<YYYY-MM-DD>:<persona>:<evidenceHash>`; only hit the server when evidence or persona changes.
- **Atomic Quota & Transparent UX**: Enforce per-minute burst and per-day fair-use caps in the Durable Object, expose `proDailyRemaining` / `proDailyLimit` via `GET /balance`, and render the real count in-app (e.g. `今日剩余 3/3 次`) instead of claiming "Unlimited".
- **Auto-Refund & Deterministic Fallback**: Atomically refund quota if the upstream LLM times out, returns non-200, or fails JSON schema validation, and synthesize a clean fallback card from Stage 2's evidence so the UI never breaks.

---

### Stage 7 — Zero-PII Micro-Feedback → Dynamic Fixture Promotion

Close the loop from production users back into the benchmark suite without ever collecting PII:
1. **In-App Micro-Feedback Bar**: Render icon-first `👍 / 👎` buttons on each AI card; tapping `👎` reveals 4 single-tap reason chips (`inaccurate`, `tone_off`, `too_generic`, `too_long`) that fire `POST /ai/feedback` with only `{ persona, reason, locale, cardType }` — **zero raw ledger/journal text, zero quota deduction**.
2. **Pull Live Aggregates**: Running `--from-feedback` queries `GET /ai/feedback/summary` and highlights the top complaint bucket (`byPersona`, `byReason`).
3. **Promote Spikes to `feedback_fixtures.json`**: Whenever any `(persona, reason)` bucket spikes (**>10% thumbs-down** or top reason), append **2–3 synthetic scenarios** reproducing that failure mode to `scripts/feedback_fixtures.json` — no Python edits required.
4. **Ratchet & Hot-Deploy**: Run the Ratchet Self-Iteration Protocol (Stage 5) and deploy via `wrangler deploy`.
