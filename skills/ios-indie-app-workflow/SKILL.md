---
name: ios-indie-app-workflow
description: >-
  Complete 8-stage indie iOS app lifecycle workflow (Idea & Monetization -> HTML Design Boards & UI Skill ->
  ios-indie-starter Bootstrap -> Swift 6 + StoreKit 2 + Edge AI Build -> 4-Layer Verification & Real-Device QA ->
  App Store Packaging & 1290x2796 Screenshots -> ASO & Offer-Code Cold-Start Launch -> Weekly KPI & Prompt Hot-Deploy).
  Use whenever planning, bootstrapping, building, verifying, shipping, or operating an end-to-end indie iOS app.
---

# Indie iOS App End-to-End Lifecycle Workflow (Idea → App Store → MRR)

Standardized 8-phase pipeline and workload benchmark for taking an indie iOS app idea to paying subscribers, distilled from **日迹 (`daymark`)**, **拾票 (`pino`)**, **毛豆漫行 (`rove`)**, and **回声英语 (`echo-learn`)**, paired with the private starter repository **`Talljack/ios-indie-starter`**.

Read the bundled reference when sizing architecture, CloudKit/Extension adders, or day-by-day effort:
- Architecture tiers, cross-app matrix, CloudKit/Extension rules & workload benchmark: [`references/ios-architecture-tiers-and-workload.md`](references/ios-architecture-tiers-and-workload.md)

---

## Skill Orchestration Map (Which Skill Owns Which Stage)

Use this workflow as the **chronological orchestrator & effort baseline**, and delegate domain depth to the companion skills below:

| Phase | Core Deliverable | Companion Skill(s) to Activate |
| :--- | :--- | :--- |
| **Phase 1: Positioning & PRD** | 1-loop JTBD, `<=4` tabs, Free vs Pro envelope, "Do NOT Build" list | `ios-indie-growth-playbook` (§1, §2, §8) |
| **Phase 2: Visual Design System** | `design/prototype.html` (390pt Light+Dark boards) + `.agents/skills/<app>-ui-design/SKILL.md` | `ui-ux-pro-max`, `ios-indie-growth-playbook` (§11) |
| **Phase 3: Template Bootstrap** | Clone `Talljack/ios-indie-starter` -> `./scripts/bootstrap.sh` + secret wiring | `keybox-secrets` (zero plaintext keys in chat/repo) |
| **Phase 4: Vertical-Slice Build & AI** | Single-feature PRs (SwiftUI + `ProPolicy` + `L(zh,en)` + Edge AI Worker) | `design-then-astra` / `gemini-to-sol` / `gemini-to-deepseek`, `app-ai-prompt-iterator` (single-shot AI), `ai-agent-feature-playbook` (multi-turn RAG/voice) |
| **Phase 5: 4-Layer QA, Council & YG Gate** | `./scripts/verify.sh` + Code-Grounded Adversarial Council + `./scripts/verify_yg_device.sh` | `product-adversarial-council` + `council-verdict-executor`, `ios-indie-growth-playbook` (§10–12) |
| **Phase 6: Release & Submission** | Legal pages (`HTTP 200`), Edge Worker deploy, `1290×2796` framed screenshots, `altool` + ASC attach | `keybox-secrets`, `ios-indie-growth-playbook` (§6, §10) |
| **Phase 7: ASO & Cold-Start Launch** | Zero-dup ASO + `promotionalText` + 100 1-Month Offer Codes + 4-platform native posts | `indie-content-repurposer` (小红书 / 即刻 / V2EX / X & Reddit) |
| **Phase 8: Weekly Ops & Iteration** | `./scripts/kpi_report.py` + ASC funnel review + `--from-feedback` AI prompt hot-deploy + v1.1 Council | `app-ai-prompt-iterator`, `product-adversarial-council` |

---

## Standard Workload Benchmark (标准开发工时基线)

**`Talljack/ios-indie-starter`** pre-wires XcodeGen 5-target architecture (`Core` + `Shared` + `App` + `Widget` + `ShareExtension`), StoreKit 2 `ProStore` + Guideline 3.1.2 `ProPaywallView` (`.offerCodeRedemption`), 6-layout `SharePosterStudioView`, deduplicated JSON `BackupService`, `AppShortcutsProvider`, `WhatsNewSheet`, Cloudflare StoreKit-OID JWS & Durable Object Quota Worker, 7-judge `eval_prompts.py`, and `error 3`-proof YG/Release scripts — **eliminating ~4.5 days of recurring boilerplate per app**:

- **Tier A — Local-First Utility / Lifestyle App (`5.0 – 6.5 Focused Days` idea-to-submission)**
  - *Reference Apps*: **拾票 (`Pino`)**, **日迹 (`Daytrace`)** *(note: restricted Apple system extensions such as `FamilyControls` / `DeviceActivity` / `NetworkExtension` / `CarPlay` add `+2–3d` — see reference doc)*.
  - *Stack*: App-Group `SwiftData` + optional private `CloudKit` + `Widget` / `ShareExtension` / `AppIntents` + Thin Cloudflare Worker & Durable Object AI Proxy (zero user database on server).
  - *Breakdown*: Phase 1 (`0.5d`) → Phase 2 (`0.5d`) → Phase 3 (`0.25d`) → Phase 4 Core & AI (`2.5–3.75d`) → Phase 5 Council & YG QA (`0.5d`) → Phase 6 ASC Release (`0.5d`) → Phase 7 Launch Pack (`0.25–0.5d`).
- **Tier B — Connected Telemetry / Rich Corpus / Multi-Extension App (`10.0 – 14.0 Focused Days` idea-to-submission)**
  - *Reference Apps*: **毛豆漫行 (`RoveDrive`)** (Go + PostgreSQL 16 on Lighthouse + Apple Watch + StandBy + `AVAssetWriter` 9:16 route video), **回声英语 (`EchoWeave`)** (Node + offline SQLite vocab corpus/TTS + multi-turn voice/CEFR eval).
  - *Breakdown*: Phase 1 (`0.5–1d`) → Phase 2 (`1d`) → Phase 3 (`0.5d`) → Phase 4 Domain Engine + Backend + AI (`5.5–8d`) → Phase 5 Real-DB + Council + YG QA (`1–1.5d`) → Phase 6 Release + Hardware/Demo Video (`1d`) → Phase 7 Launch Pack (`0.5d`).

---

## The 8-Phase Execution Protocol

### Phase 1: Idea Validation, Positioning & Monetization Envelope (`0.5d`)
Lock business economics and scope boundaries **before** writing code:
1. **Zero-Login Tool-First Core (Guideline 5.1.1)**: Users must complete the core 15-second value loop on first launch without creating an account.
2. **Ruthless Navigation (`<= 4` Tabs)**: `Today (Core Loop)` · `Insights (7d Free / Month-Year Pro)` · `Studio / Explore` · `Profile (Backup + Pro)`.
3. **Free vs. Pro Boundary (Zero Marginal Cost + Capped AI)**:
   - **Always Free**: Core daily logging, Home Screen Widget, Siri/Shortcuts quick entry, and **1-tap full JSON Backup & Deduplicated Restore** (never hold user data hostage).
   - **Pro (`Monthly ¥6–18` / `Yearly ¥28–98 with 7-Day Free Trial` / optional `Lifetime ¥68–128`)**: Monthly/Yearly deep aggregations & heatmaps, 5+ editorial Share Poster layouts (`3×` Retina watermark-free + video/PDF exports), full-history CSV/GPX/PDF batch export, and scheduled once-daily AI recaps + follow-up Q&A.
   - **Margin Guardrail**: Whenever offering a Lifetime SKU (`拾票` / `日迹`), enforce strict Durable Object daily Pro AI caps (`PRO_DAILY_LIMIT = 3..5/day`) + global daily circuit breaker so annualized per-user LLM cost stays `< ¥1.5/yr`.
4. **Deliverable**: Write `docs/PRD.md` (from `docs/PRD_TEMPLATE.md`) including an explicit **"Do NOT Build in v1.0"** list.

---

### Phase 2: HTML Visual Design Boards & Project Design System (`0.5 – 1d`)
Never jump straight into SwiftUI and drift into stock iOS `Form {}` / `List {}` screens:
1. **4–6 Screen HTML Prototype (`design/prototype.html`)**:
   - Following `echo-learn/design/redesign-v2-*.html` and `aimday/design/redesign/prototype.html`, lay out the Hero screen, Core Editor sheet, Share Poster Studio, and Paywall side-by-side at `390pt` in **both Light and Dark Mode** to lock palette, typography, and card density in minutes.
2. **Codify Project UI Skill (`.agents/skills/<app>-ui-design/SKILL.md` & `AGENTS.md`)**:
   - Customize `AppTheme` semantic Light/Dark tokens (at most **1 primary brand accent** per screen; warm paper in Light, stepped slate/obsidian in Dark) and enforce all SwiftUI craft & anti-pattern rules in `.agents/skills/app-ui-design/SKILL.md` + `ios-indie-growth-playbook` §11 (custom `AppPageShell` + `.appCardSurface()`, explicit `Toggle` `.tint(...)`, `3×2 LazyVGrid` for 4–6 presets, `AppFlowLayout` for variable tags, iOS 26 Liquid Glass native `SheetCloseToolbarItem` `xmark`, `.monospacedDigit()`).
3. **App Icon**: Customize and run `python3 scripts/generate_icon.py` (`1024×1024`).

---

### Phase 3: Architecture Selection & Starter Template Bootstrap (`0.25 – 0.5d`)
Instantiate **`Talljack/ios-indie-starter`** in one command (includes an automatic zero-leak placeholder check):
```bash
gh repo clone Talljack/ios-indie-starter <new-app-slug>
cd <new-app-slug> && rm -rf .git && git init
chmod +x scripts/*.sh
./scripts/bootstrap.sh --name <PascalName> --slug <slug> --display "<中文名>" --bundle-prefix com.talljack
./scripts/verify.sh
```
- **SwiftData + Optional CloudKit Rules**: `PersistenceFactory` places SwiftData in the shared **App Group** container on signed devices (for Widgets / ShareExtension / background `AppIntents`) and falls back cleanly on unsigned Simulators. If enabling private CloudKit sync (`iCloud.<bundleId>`), keep **zero `@Attribute(.unique)`**, **zero non-optional `@Model` relationships**, default values on every field, and force `cloudKitDatabase: .none` on Simulator & `-ui-test` runs.
- **Secrets Wiring**: Store and inject `DEEPSEEK_API_KEY`, `EVAL_BYPASS_SECRET`, Cloudflare tokens, and App Store Connect API keys strictly via **`keybox-secrets`** (`kb run -w ...`).

---

### Phase 4: Vertical-Slice Feature Development & AI Self-Iteration (`2.5 – 8d`)
Build **one vertical feature per branch/PR** (optionally delegating specified slices via **`design-then-astra`** / **`gemini-to-sol`**):
1. **Per-Feature 4-Box Definition of Done**:
   - **UI Craft**: Follows `.agents/skills/app-ui-design/SKILL.md` across `375pt` SE width through `640pt` centered iPad/Foldable column (`UIRequiresFullScreen = false`).
   - **Bilingual Parity**: Atomic AppGroup-first `L("中文", "English")` + `WidgetCenter.shared.reloadAllTimelines()`; `python3 scripts/l10n_audit.py` passes 100%.
   - **Zero-Bypass Pro Gate**: Both UI affordance (`ProCrownPill` / preview banner) AND action handler check `ProPolicy` + `proStore.isPro`, opening contextual `ProPaywallView(highlightedFeature:)`.
   - **Tests**: Domain logic tested in `Core/Tests/` (`swift test`); every bug fix carries a regression test; Tier B SQL queries carry real-PostgreSQL 16 integration tests.
2. **Competitor Migration, Shortcuts & Viral Share Studio**:
   - Ship an interactive 3-step CSV/JSON migration guide for users switching from competing apps (`pino` / `rove`), Siri/Action Button shortcuts (`AppShortcutsProvider`), and 6 distinct layouts in `SharePosterStudioView` (shadow-free `ImageRenderer` `3×` PNG + `ShareLink` + Save to Photos + Privacy Mask `••••`).
3. **In-App AI Build, Guideline 5.1.2(i) Consent & Prompt Ratchet (`app-ai-prompt-iterator`)**:
   - **Guideline 5.1.1(i) / 5.1.2(i) Third-Party AI Consent**: Gate external LLM transmission behind a 1-time inline disclosure & consent toggle (`ai.thirdPartyConsentGranted.v1`), wait for `proStore.hasCompletedInitialRefresh` before firing cold-launch AI calls, cap free auto-triggers to `1/day`, and surface `HTTP 402` as a clear Pro upgrade CTA.
   - **Edge Prompt & 150-Case 7-Judge Eval**: Build compact deterministic `EvidenceBuilder` lines, host prompts in `Server/src/index.js` (`thinking: { type: 'disabled' }`, `AbortSignal.timeout(12_000)`, Apple StoreKit OID JWS verification in `appleJws.js`), and run `Server/scripts/eval_prompts.py` (passing `EVAL_BYPASS_SECRET` via KeyBox so benchmarks never trip production's global circuit breaker) to `≥ 98–100%` pass.

---

### Phase 5: 4-Layer Verification, Adversarial Council & Physical YG Gate (`0.5 – 1.5d`)
Never merge into `main` or submit to App Review on Simulator builds alone:
1. **Layer 1 — Fast Deterministic Gate (`./scripts/verify.sh`)**:
   - Runs `l10n_audit.py`, `Core` `swift test`, `Server` `node --test` (JWS OID check, `/feedback` allowlist, quota refund, `X-Eval-Secret`), 7-judge self-test, and Simulator `SKTestSession` trial + lifetime lifecycle tests.
2. **Layer 2 — Code-Grounded Adversarial Council (`product-adversarial-council` → `council-verdict-executor`)**:
   - Before v1.0 release (and major v1.x milestones), run **`product-adversarial-council`** against the real codebase (`Strict Apple 3.1.2/5.1.1 Reviewer + Picky User` vs `Margin-Protecting Indie Architect`) and execute all P0/P1 verdict fixes via **`council-verdict-executor`**.
3. **Layer 3 — Mandatory Physical iPhone YG Acceptance (`./scripts/verify_yg_device.sh`)**:
   - Build, install, and run XCUITests on physical iPhone **YG** (`00008160-00094D213891400A`) using isolated `-derivedDataPath`, `CODE_SIGN_STYLE=Automatic`, `PROVISIONING_PROFILE_SPECIFIER=""`, `DEBUG_INFORMATION_FORMAT=dwarf`, and `-collect-test-diagnostics never`.
   - **Visual Screenshot Audit**: Export and visually inspect every new/changed screen on a real iPhone (Light + Dark, `zh-Hans` + `en`, empty + populated, `375pt`/Foldable widths, 100% airplane-mode offline resilience, and zero personal notification banners).
4. **Layer 4 — Over-the-Top Upgrade & Backup Round-Trip**:
   - Verify default-valued SwiftData migration over populated legacy data on YG, `WhatsNewSheet` suppression on fresh installs vs trigger on version bump, and JSON export → deduplicated restore round-trip.

---

### Phase 6: App Store Packaging, Framed Screenshots & Submission (`0.5 – 1d`)
Execute `docs/APP_STORE_RELEASE_CHECKLIST.md` end-to-end:
1. **Public Legal & Support Pages (`HTTP 200`)**:
   - Publish `docs/blog-pages/privacy.md` (disclosing Local-First storage + anonymized opt-in AI model partner) & `support.md` to `https://www.talljack.me/<slug>/privacy` & `/support`, and curl-verify `HTTP 200`.
2. **Production Backend & Edge AI Go-Live**:
   - Deploy Worker cleanly: `cd Server && env -u http_proxy -u https_proxy -u ALL_PROXY npx wrangler deploy`.
   - Inject `DEEPSEEK_API_KEY` and `EVAL_BYPASS_SECRET` via KeyBox + `wrangler secret put`, and verify `/health` returns `{"ok":true,"modelConfigured":true}`.
3. **App Store Connect Subscriptions & Territories**:
   - Configure Monthly, Yearly (`ONE_WEEK` `FREE_TRIAL` Introductory Offer), and optional Lifetime across `CHN`, `USA`, `HKG`, `TWN`, `JPN`, `SGP`, `GBR`, `CAN`, `AUS`, and **attach the subscription products directly onto the v1.0 version submission**.
   - Ensure `ProPaywallView` dynamically displays billing period (`/月`/`/mo`, `/年`/`/yr`) in both CTA and renewal disclosure (Guideline 3.1.2(c)) and includes `兑换优惠码 / Redeem Code` (`.offerCodeRedemption`).
4. **Top-App Framed Composite Screenshots (`1290×2796` for 6.7"/6.9")**:
   - Capture 5–6 populated real-device screenshots on a real iPhone, drop into `marketing/raw/`, run `python3 marketing/generate_appstore_screenshots.py` (`zh-Hans` + `en-US`), and inspect all output PNGs (Slides 1–3: **Hero Loop → Visual Wow Pro Feature → Poster Studio / AI Insight**).
5. **Release Archive, `altool` Upload & ASC Attachment**:
   - Archive with official **Release Xcode** (`ITSAppUsesNonExemptEncryption = false`, `PrivacyInfo.xcprivacy` bundled in App + Widget + ShareExtension) and upload via `kb run -w apple/asc -- ./scripts/release_archive.sh --upload`.
   - Smoke-test once via **TestFlight** on YG, attach the build via App Store Connect API / Web (`releaseType: AFTER_APPROVAL`), populate `whatsNew` + `promotionalText`, and attach clear Review Notes (+ unlisted YouTube / public R2 hardware demo video when hardware/OAuth pairing is involved).

---

### Phase 7: ASO & Cold-Start Launch Distribution (`0.25 – 0.5d`)
1. **Zero-Duplication Bilingual ASO (`marketing/ASO_PACK_TEMPLATE.md`)**:
   - Split search terms with zero word overlap across **App Name (`≤30`)**, **Subtitle (`≤30`)**, and **Keywords (`≤100`, comma-separated, no spaces)** in `zh-Hans` and `en-US`, plus live **`promotionalText` (`≤170` chars)**.
2. **100 One-Time 1-Month Free Offer Codes**:
   - Generate 100 one-time **1-Month Free Pro** Offer Codes in App Store Connect and distribute **strictly 1-on-1 via DM** (`~50` 小红书, `~25` 即刻/V2EX, `~25` X/Reddit — redeemable in 1 tap via the Paywall's `Redeem Code` button) to collect real user feedback and break **20–50 5-star reviews**.
3. **4-Platform Native Launch Posts (`indie-content-repurposer`)**:
   - Export real `3×` Retina posters (or 8s `9:16` videos) from your own YG dogfooding and invoke **`indie-content-repurposer`** for native zero-AI-cliché posts on **小红书** (aesthetic poster post + quantified pain-point post; zero body URLs), **即刻**, **V2EX (`分享创造`)**, and **X / Reddit**.

---

### Phase 8: Post-Launch Operations & Self-Iteration Flywheel (`Weekly 1 – 2h`)
1. **5 Core Zero-SDK KPIs (`./scripts/kpi_report.py` + ASC Analytics + Xcode Organizer)**:
   - Track every Friday: **Store Page CVR (`≥ 8%`)**, **D1/D7 Retention & Crash-Free (`≥ 99.8%`)**, **Trial Start & Trial→Paid Rate**, **Annualized Per-User AI Cost (`< ¥1.5/yr`)**, and **5-Star Rating Velocity** (`ReviewPromptService` 90-day cooldown + `mailto:` negative-review diversion).
2. **4-Second Edge AI Prompt Hot-Iteration (`app-ai-prompt-iterator`)**:
   - Run `kb run -w <app>/eval -- python3 Server/scripts/eval_prompts.py --base-url <PROD_URL> --workers 10 --from-feedback` (using `EVAL_BYPASS_SECRET` so production's global circuit breaker is untouched).
   - Promote any `>10%` thumbs-down `(persona, reason)` bucket into `Server/scripts/feedback_fixtures.json`, refine Edge prompts, re-verify `≥ 98–100%` across 7 judges, and `wrangler deploy` in ~4s without App Store review.
3. **Portfolio Cross-Promotion & Next-Version Council**:
   - Add the new App Store link to `ReviewPromptService.sisterApps` across **日迹 · 拾票 · 毛豆漫行 · 回声英语**, and run **`product-adversarial-council`** before scoping v1.1+.
