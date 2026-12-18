---
name: product-adversarial-council
description: Conduct a code-grounded, 2-round adversarial multi-persona product & architecture debate with a binding Leader Arbiter for any Web SaaS or iOS App. First builds a complete Feature & Monetization Inventory directly from the codebase, then dynamically generates 2–3 conflicting stakeholder personas to exhaustively expose bugs, security holes, UX breaks, and monetization leaks, runs Round 1 independent critique + Round 2 cross-rebuttal, and finishes with a Leader Verdict ready to hand directly to council-verdict-executor.
---

# Product Adversarial Council (多角色代码级对抗评审 + Leader 裁决)

Replace polite, generic single-agent product reviews with a **code-grounded, 2-round adversarial debate + binding Leader Verdict** between 2–3 conflicting stakeholders dynamically tailored to the target App's real features.

---

## Phase 0: Mandatory Codebase Feature & Monetization Map (先读代码摸清全貌，禁止盲审)

**CRITICAL RULE**: Never spawn debating agents before mapping what the app *actually* ships today. Blind personas produce generic platitudes; code-grounded personas catch real copy bugs, security holes, margin leaks, empty states, and missing rate limits.

Before launching Round 1, inspect the target repository (read-only) and assemble a concise **App Feature Brief** covering:
1. **Core Pages / Screens & Navigation**: Landing/Onboarding, main workflow screens, settings, pricing/paywall (`src/app/**` for Web, `Views/**` for iOS).
2. **Monetization & Quotas**: Exact Free vs Pro / Lifetime prices, trial rules, paywall copy, API/AI rate limits, webhook/StoreKit flows.
3. **Retention & Growth Loops**: Weekly recaps, streaks, sharing/OG cards, notifications/emails, referral/SEO mechanics.
4. **Infra & Constraints**: Single-dev maintenance surface, DB/storage patterns, Cron jobs, third-party API costs (LLM, Search, Email).

Pass this **App Feature Brief** + exact file paths into every Round 1 debater prompt so every critique cites real `file:line`.

---

## Phase 1: Dynamic Conflicting Persona Generation (按 App 形态动态生成利益冲突角色)

Pick **2–3 personas with genuine economic/UX tension** based on Phase 0's Feature Map:

- **Indie Web SaaS / Creator Tool**:
  - *Persona A (Picky Target User & UX Auditor — Beginner + Paid Veteran)*
  - *Persona B (Ruthless Growth & Conversion PM — SEO, Activation, LTV)*
  - *Persona C (Pragmatic Solo Margin Architect — Security, Cost, Maintainability)*
- **Subscription iOS App (Utility / Health / Learning / Finance)**:
  - *Persona A (Free-Tier User + Strict Apple 3.1.2/5.1.1 Reviewer)*
  - *Persona B (Indie iOS Growth PM — ASO, Trial Paywall, Retention)*
  - *Persona C (SwiftUI & Edge Cost Architect — StoreKit 2, Offline-First, AI Cap)*
- **Two-Sided Marketplace / Community**:
  - *Supply Side* vs *Demand Side* vs *Anti-Cold-Start Solo Architect*.

---

## Phase 2: Round 1 — Exhaustive Independent Code-Grounded Opening Fire (最大化暴露问题)

Spawn the 2–3 personas **in parallel** (read-only; use `delegate_task` if a specific model like Carbon/Opus is requested, otherwise native subagents). Each persona MUST:
- Inspect real codebase files from Phase 0 (zero edits).
- **Expose as many concrete, code-verified problems as possible** — do NOT artificially stop at 2–3 bullets if there are real security vulnerabilities, broken toggles, copy mismatches, empty-state traps, or margin leaks. Every finding MUST cite `file:line`.

---

## Phase 3: Round 2 — Cross-Rebuttal & 1/5-Cost Pragmatic Compromise

Spawn **fresh Round 2 agents** feeding each side the exact findings and objections of the other sides:
- **Immediate P0 Concessions**: Security holes, broken UI controls, pricing copy contradictions, conversion blockers.
- **Hard Pushbacks + 1/5-Cost Substitutes**: Refuse bloated engineering (in-app IM, thin pSEO spam, duplicate state machines) and propose a **1/5-dev-cost substitute** delivering 80% of the value.

---

## Phase 4: Leader Arbiter Verdict (Leader 终局裁决)

Act as (or invoke a dedicated) **Product & Engineering Leader / Arbiter** who reads the complete Round 1 + Round 2 clash log with zero bias toward any single persona, resolves every deadlock, and issues a **binding Verdict Spec**:

1. **Core Clashes Table**: `Topic | Persona Objections | Leader Ruling | Rationale`
2. **Exhaustive Issue Ledger (Grouped by Verdict)**:
   - **`SHIP NOW · P0 (Security / Broken / Trust)`**: Exact `file:line`, root cause, and fix requirement.
   - **`SHIP NOW · P1 (1/5-Cost High-ROI Growth/UX)`**: Exact `file:line`, 1/5-cost implementation spec, and expected ROI.
   - **`DEFER (Tech Debt Backlog)`**: Recorded in `docs/TECH_DEBT.md` with clear scale trigger.
   - **`REJECT / DO NOT BUILD`**: Permanently blocked to protect solo-founder focus and margins.
3. **Hand-Off Ready**: Format the `SHIP NOW` P0 + P1 items cleanly so they can be executed end-to-end immediately by **`$council-verdict-executor`**.
