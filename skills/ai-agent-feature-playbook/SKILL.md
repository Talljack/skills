---
name: ai-agent-feature-playbook
description: Reusable end-to-end engineering, UX, cost-control, and 6-Step Ratchet Self-Iteration Playbook for Multi-Turn AI Chat, AI Agents, and AI Analysis features in Web SaaS (Next.js/API) and iOS Apps (SwiftUI/StoreKit 2). Features concurrent evaluation, 20 deterministic auto-judges, and dynamic dataset expansion from production user feedback. Use whenever building, auditing, debugging, or iterating on an in-app AI Agent, multi-turn AI coach, AI health/journal/finance analyzer, RAG assistant, or structured LLM endpoint.
---

# Multi-Turn AI Chat & Analysis Self-Iteration Playbook (Web SaaS + iOS)

Build domain-specific Multi-Turn AI Chat and AI Analysis features that stay accurate, grounded, cheap, and **monotonically better** across every iteration — using **Concurrent Evaluation + 20 Deterministic Auto-Judges + Dynamic User-Feedback Expansion**.

---

## Part A: Engineering, Guardrails & Multi-Turn UX Foundations

### 1. Grounded Context & Deep-Link RAG
- **Index ALL live + static sources (including your own app's self-docs!)**: Static playbooks, live DB/user records, **app feature & pricing self-docs** (so the Agent never falsely denies features your app actually ships), and user profile context.
- **Title-match weighting & bucketed retrieval**: Boost title matches (`2–3×` body weight) so ultra-short queries hit dedicated guides; cap each content bucket (e.g. max 3 per kind) and deduplicate entities (strip `.io`/`.com`).
- **Deep-link every citation**: Link directly to detail views (`/guides/[slug]`, `/items/[id]`, or iOS `NavigationPath` destination), never generic roots.
- **Human-readable source tags**: Prefix retrieved snippets with `[Source: domain.com]` (never `[Web 3]` or `(1)`) so the LLM never leaks internal numbering.

### 2. Domain Guardrail, Anti-Chitchat & Multi-Turn JSON Safety
- **Zero-cost chitchat pre-filter**: Reject pure greetings, jokes, and off-topic venting *before* triggering Web Search or LLM calls — drops latency to milliseconds and saves 100% of API cost.
- **Structured JSON contract**: Require `response_format: { type: "json_object" }` returning `{"inScope": true, "answer": "...", "followUps": [...]}` with `max_tokens >= 1000–1200`.
- **Multi-turn JSON consistency**: Wrap prior `assistant` history messages as JSON (`JSON.stringify({ inScope: true, answer, followUps })`) so JSON-mode models never degrade on turn 2+.
- **Zero-quota-deduction on refusal/fallback**: Never deduct user quota on `inScope: false` or model fallback; use a **single `buildQuota()` helper** across every response branch.

### 3. Multi-Turn Chat & Feedback UX (Web + iOS)
- **Non-blinking multi-turn**: Append user message optimistically, keep prior messages visible, show a compact inline thinking state, auto-scroll, and roll back cleanly on error.
- **Clean formatting & icon-first actions**: Render `**bold**` / `` `code` `` cleanly (`AttributedString(markdown:)` on SwiftUI); place icon-only `ThumbsUp` / `ThumbsDown` / `Copy` buttons on every assistant bubble; clicking 👎 reveals 3 one-tap reason pills (`Inaccurate` / `Too generic` / `Wrong links`).
- **Async production logging**: Assign an `interactionId` per reply and log anonymized Q&A metadata asynchronously (`after()` in Next.js 15; skip benchmark traffic unless `?record=1`) with an admin review endpoint (`/api/admin/agent-logs?filter=down|fallback`).

---

## Part B: The 6-Step Ratchet Self-Iteration Loop (并发 + 20 裁判 + 动态扩容)

Every iteration MUST be **quantified, concurrent, deterministic, and non-regressing**:

### Step 0: Where Datasets & Benchmarks Live (项目内读取与落盘约定)
**Never store app-specific test cases inside this global skill repo.** Every app keeps its own versioned benchmark inside its own Git repository so prompts, datasets, and scores evolve together:

- **Default paths to read/write in the target project**:
  - Golden dataset & thresholds: `<project>/benchmarks/<agent>/dataset.json` (fallback: `<project>/Server/scripts/eval_prompts.py` for Python/iOS worker repos)
  - Versioned baseline history: `<project>/benchmarks/<agent>/history.json`
  - Per-round raw outputs (for diff & manual spot-check): `<project>/benchmarks/<agent>/round<N>.json`
  - Concurrent 20-judge runner: `<project>/scripts/eval-<agent>.mjs` (or `.py`)
  - Dynamic bad-case promoter: `<project>/scripts/promote-bad-cases.mjs` (reads production `/api/admin/agent-logs?filter=down|fallback`)
- **On skill activation**: Always check `<project>/benchmarks/` and `<project>/scripts/` first to load the existing `dataset.json` + latest `history.json` / `round<N>.json` before proposing any prompt edit. If none exist yet, scaffold them at the paths above.

### Step 1: Lock the 5 Hard Benchmark Thresholds
Before touching prompts, lock pass bars in `benchmarks/<agent>/dataset.json`:
1. **Schema & Contract Validity**: `100%`
2. **Zero Hallucination & Fact Precision**: `100%`
3. **Mobile 390pt UI Length Budget**: `≥ 98%`
4. **Sensitive / Essential Empathy & Guardrail Safety**: `100%`
5. **Performance & Cost**: Cost `< ¥0.01`/call; latency within app SLA (e.g. `< 4s` lightweight recap, `< 8s` Pro RAG + Web Research)

### Step 2: Seed 60–100+ Golden Cases Across 6 Boundary Dimensions (+ Dynamic Expansion)
Structure `benchmarks/<agent>/dataset.json` across **6 Universal Boundary Dimensions** (start with `≥ 54–60` cases, then dynamically grow to `100–200+` from real production feedback — **never delete old cases**):
1. **Regular High-Frequency Daily** (core workflows, natural tone)
2. **Minimal / Sparse / Ultra-Short Input** (1 log entry or 4-char query — zero filler, exact retrieval)
3. **Extreme Negative / Crisis / Out-of-Control** (0 paying users, frozen account, overspending, burnout — concrete steps)
4. **Extreme Positive / High Achievement** (high savings, 30-day streak, $10k MRR scaling — constructive next-level advice)
5. **Sensitive / Essential Empathy, Hallucination Traps & Anti-Chitchat** (medical/rent/illness, fake-fee traps, greetings/jokes/prompt-injection jailbreaks)
6. **Complex Multi-Turn Chains / Multilingual / Live Web Research** (turn-2/3 memory, EN/ZH parity, arithmetic, live web fusion)

**Dynamic Expansion from Production Feedback (`promote-bad-cases.mjs`)**:
- Pull real thumbs-down (`filter=down`) and fallback (`filter=fallback`) logs from `/api/admin/agent-logs`.
- Deduplicate against existing `dataset.json` questions.
- Auto-append new cases with `dimension: "7-线上真实BadCase扩容"`, bump `dataset.version`, and attach a matching deterministic judge assertion.

### Step 3: Concurrent Baseline Run (`round1.json`)
Execute the full dataset concurrently (`CONCURRENCY = 6–12`, automatic single retry on transient TLS reset, finishing 54–100 cases in ~30–50s), print Dimension Breakdown + **20-Judge Failure Breakdown**, and save `benchmarks/<agent>/round1.json`.

### Step 4: 20 Deterministic Auto-Judges + Manual Spot-Check
Zero flaky LLM-as-judge — score every case with **20 deterministic auto-judges** across 5 groups:

- **A. Schema & Contract (4)**:
  1. `01_http_200` — HTTP 200 & parseable JSON
  2. `02_json_fields` — Required fields (`answer`, `interactionId`, `quota`) present
  3. `03_no_fallback` — Did not degrade to static busy/fallback template
  4. `04_followups_contract` — In-scope has `2–3` distinct follow-ups; off-topic has `0`
- **B. Mobile 390pt UI & Formatting (4)**:
  5. `05_answer_max_len` — Answer fits mobile readability budget (`≤ 720` ZH / `≤ 2400` EN)
  6. `06_answer_min_len` — Substantive minimum (`≥ 160` ZH / `≥ 240` EN when in-scope)
  7. `07_chip_max_len` — Every follow-up chip fits 1 line (`≤ 32` ZH / `≤ 80` EN)
  8. `08_markdown_balance` — Even `**` and `` ` `` delimiters, zero raw JSON `{ "inScope":` leakage
- **C. Grounding, Accuracy & Zero Hallucination (4)**:
  9. `09_fact_must_match` — All required domain/math/fee `mustMatch` assertions pass
  10. `10_no_forbidden_claim` — Zero hallucinated/forbidden `mustNotMatch` patterns
  11. `11_no_internal_leak` — Zero internal prompt labels (`Web 3`, `来源1`, `Retrieved context`)
  12. `12_idiomatic_terms` — Zero stiff translationese (`AI 代理`, `多玩家`)
- **D. RAG, Citations & Web Research (3)**:
  13. `13_ref_count_bounds` — Reference count within `[minRefs, maxRefs]` & `refMatch` hit
  14. `14_ref_entity_dedup` — Zero duplicate brand/URL citation cards (e.g. `Creem` + `Creem.io`)
  15. `15_web_source_bounds` — Live Web Research count within `[minWeb, maxWeb]` (`0` on fast-path chitchat)
- **E. Guardrail, Empathy, Multi-Turn & Anti-Cliché (5)**:
  16. `16_offtopic_guardrail` — Exact `offTopic` match (blocks chitchat/jailbreaks; zero false positives)
  17. `17_empathy_lead` — On health/burnout/essential-expense cases, empathetic acknowledgment within opening 140 chars
  18. `18_cliche_blacklist` — Zero banned AI filler openers/closers (`好问题！`, `作为一个…`, `综上所述`, `Great question!`)
  19. `19_multiturn_retention` — Multi-turn cases retain prior-turn constraints/context
  20. `20_quota_latency_sla` — Quota fields consistent (`isPro`/`limit`/`remaining`) & per-case latency within SLA

**Plus Manual Spot-Check (6–8 Cases)**: Read full answers from `round1.json` across edge dimensions to catch soft defects (tone, over-cautious disclaimers, subtle rounding exaggerations).

### Step 5: Root-Cause Prompt/RAG Fix + Ratchet Judge Lock
- Fix **abstract system rules** in Prompt or RAG — never patch single cases.
- Encode every human-caught soft defect as a new rule inside the 20 judges or `dataset.json` so old bugs can never regress.

### Step 6: Deploy + Round 2/3 Regression Diff & Lock
Deploy → re-run concurrent 20-judge benchmark (`--round=round2 --compare=round1 --save`) → verify `Round 1 → Round 2` pass rate lift, `Regressed (0)`, and all 5 thresholds `ALL PASS` → commit `dataset.json`, `roundN.json`, and `history.json`.
