---
name: council-verdict-executor
description: Execute, polish, and verify all approved P0/P1 items from a product-adversarial-council Leader Verdict end-to-end. Strictly follows ios-indie-growth-playbook for iOS apps (with mandatory real-device verification) and saas-indie-growth-playbook for Web SaaS (with mandatory live production verification), proactively fixing any secondary defects discovered during testing.
---

# Council Verdict Executor (裁决问题全量开发与真机验收闭环)

Take the binding **Leader Verdict (`SHIP NOW` P0 + P1 items)** produced by **`$product-adversarial-council`** and execute the complete **Implementation → Build → Real-Device / Live-Prod Verification → Skill Distillation** loop without leaving half-baked fixes behind.

---

## Step 1: Load Platform Playbook & Lock Scope

Before writing any code, detect the target app platform and read its mandatory playbook:
- **iOS App (SwiftUI / UIKit / StoreKit 2)**: MUST read and strictly follow **`$ios-indie-growth-playbook`**:
  - StoreKit 2 subscription & free-trial paywall + Apple 3.1.2 / 5.1.1 compliance (`Restore Purchases`, EULA, Privacy, auto-renew disclosure).
  - Icon-first SF Symbols buttons with clear accessibility labels (never stack verbose text buttons).
  - Low-cost scheduled AI triggers & server-side rate limits / entitlement checks (never trust client `isPro`).
  - Local-first speed, JSON backup/restore, ASO & localization, Light/Dark & Dynamic Type polish.
- **Web SaaS (Next.js / Supabase / Stripe / Creem)**: MUST read and strictly follow **`$saas-indie-growth-playbook`**:
  - Server-side auth, RLS, ownership checks, `https://`-only URL validation, and atomic rate limits.
  - Zero-FOUC Light/Dark theme, 390px mobile responsiveness, bilingual i18n consistency, and live checkout auto-resume.

Order execution strictly: **P0 Security & Data Integrity → P0 Broken Controls & Copy Bugs → P1 1/5-Cost Growth/UX Upgrades**.

---

## Step 2: Execute All Approved Verdict Items Cleanly

- Fix every approved item at its **root cause** (exact `file:line` from the Leader Verdict).
- Enforce **Proactive Fix & Verify**: if you spot any adjacent copy mismatch, broken toggle, or security gap while editing a file, fix it in the same batch instead of leaving it behind.
- Record all `DEFER` items cleanly in `<project>/docs/TECH_DEBT.md` with explicit scale triggers so nothing is lost.
- Never implement items ruled `REJECT / DO NOT BUILD` by the Leader.

---

## Step 3: Mandatory Real-Device / Live Production Verification (严禁仅凭编译通过交差)

### For iOS Apps — **Mandatory Real Physical Device Verification (真机验收)**
Never declare an iOS verdict complete based only on `xcodebuild` or Simulator screenshots:
1. Build for the connected physical iOS device (`xcodebuild` / `devicectl` / Xcode run) and install the updated `.app`.
2. Verify EVERY modified screen & flow directly on the real device:
   - Launch speed, 390pt/actual screen layout, Light & Dark mode contrast, icon-first buttons, safe areas.
   - StoreKit 2 Paywall rendering, `Restore Purchases`, free-vs-Pro feature gating, and AI quota/error states.
   - Capture/inspect real-device screenshots or logs to confirm zero runtime warnings, layout clipping, or crashes.
3. If no physical device is currently connected or unlocked, explicitly stop and ask the user to connect/unlock the iPhone before claiming verification complete.

### For Web SaaS — **Mandatory Production Build & Live Smoke Verification**
1. Run full production build (`npm run build` / TypeScript typecheck) — must exit `0`.
2. Commit, push, and deploy to production (`vercel deploy --prod`).
3. Run live HTTP & security smoke tests against the deployed production URL:
   - Confirm unauthenticated / spoofed requests return `401`/`403`/`400`.
   - Confirm all modified public pages return `HTTP 200` with clean copy and zero regressions.
   - If AI Agent or prompt logic was touched, run the project's benchmark (`eval-*.mjs`) to confirm zero regressions.

---

## Step 4: Post-Execution Distillation & Report

- If execution uncovered a new reusable engineering guardrail, UI pattern, or security pitfall, distill it concisely into `$ios-indie-growth-playbook`, `$saas-indie-growth-playbook`, or `$ai-agent-feature-playbook`.
- Report concisely with: (1) Verdict items completed (`file:line`), (2) Real-device / live-prod verification evidence, and (3) Deployed commit SHA.
