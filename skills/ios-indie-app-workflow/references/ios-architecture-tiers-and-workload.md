# Architecture Tiers, Cross-App Empirical Matrix & Workload Benchmark

Distilled from 4 shipped indie iOS repositories:
- **日迹 (`daymark` / `Daytrace`)**: Unified daily timeline combining ScreenTime (`DeviceActivityReport` / `Monitor`) extensions, HealthKit, Calendar, Location footprints, `AppShortcutsProvider` automations, 4 footprint posters, GPX/CSV/MD export, `.offerCodeRedemption`, and 4-tone AI morning recaps.
- **拾票 (`pino` / `Youji`)**: Local-first + opt-in CloudKit receipt-aesthetic expense tracker with `Core` SwiftPM package, App-Group `PersistenceFactory`, 6-layout × 8-theme Share Studio, competitor CSV/OCR import review, and Cloudflare Worker + Durable Object StoreKit 2 JWS AI proxy (`153`-case 7-judge eval).
- **毛豆漫行 (`rove` / `RoveDrive`)**: Dark-cockpit EV companion with Go + PostgreSQL 16 on Tencent Cloud Lighthouse (`telemetry.youxuplan.top`), Apple Watch 8-action controls, StandBy widget, 176-country lit footprint map, `AVAssetWriter` 9:16 route video exporter, and IRS/HMRC tax PDF/CSV reports.
- **回声英语 (`echo-learn` / `EchoWeave`)**: All-in-one CEFR A1–C2 English listening/dictation/speaking/reading app with offline SQLite vocabulary corpus, on-device Speech/Personal Voice TTS, Guideline 5.1.2(i) third-party AI consent gate, iCloud sync, and Node AI/content backend (`125`-case + `30`-turn stress eval).

---

## 1. Architecture Decision Matrix: Tier A vs. Tier B

Always default to **Tier A** unless one of the three Tier B triggers applies:

| Decision Factor | Tier A: Local-First + Thin Edge AI Proxy (Default — 80% of Apps) | Tier B: Connected Client + Dedicated Backend (`Go/Postgres` or `Node/SQLite`) |
| :--- | :--- | :--- |
| **When to Choose** | Trackers, journals, finance, habits, focus timers, health companions, photo/poster tools (`拾票`, `日迹`) | Hardware/IoT webhooks & background telemetry (`毛豆漫行`), large dynamic streaming catalogues (`回声英语`), or cross-platform web+iOS shared accounts |
| **User Data Storage** | App-Group `SwiftData` (`PersistenceFactory`) + optional private `CloudKit` + Free JSON Backup | On-device cache/`SwiftData` + PostgreSQL 16 (with mandatory real-PG integration tests) or server SQLite/object storage |
| **Authentication** | **Zero login** (device anonymous SHA-256 `X-App-Client` + cryptographic StoreKit 2 JWS for Pro) | Zero-login guest exploration first + Sign in with Apple (and optional Google OAuth) + mandatory in-app Account Deletion |
| **AI & Cost Protection** | `Server/` Cloudflare Worker + Durable Object (`appleJws.js` + `quota.js`), `wrangler deploy` in ~4s, $0–$5/mo | Same Edge Worker OR dedicated service endpoint with atomic per-account daily quota + global circuit breaker |
| **Ops Burden** | Near zero (serverless, zero user DB migrations, zero PII storage liability) | Medium (systemd services on Lighthouse VPS, DB backups, health checks, `./scripts/kpi-report.sh`) |

> **Special System Extension Adder (`+2.0 – 3.0 Focused Days`)**: If a Tier A app requires restricted Apple frameworks/extensions such as **ScreenTime (`FamilyControls` / `DeviceActivityMonitor` / `DeviceActivityReport` as in `日迹`)**, **`NetworkExtension`**, or **`CarPlay`**, budget an additional **2–3 days** (plus Apple entitlement approval lead time) for extension memory limits (`< 50MB`), IPC bridging via App Group snapshots, and signed physical-device-only debugging.

---

## 2. Standard Day-by-Day Workload Benchmark (With `ios-indie-starter`)

Use these numbers as the canonical planning baseline whenever scoping a new iOS app:

| Lifecycle Phase | Key Activities & Artifacts | Tier A Effort | Tier B Effort | What `ios-indie-starter` Saves |
| :--- | :--- | :--- | :--- | :--- |
| **1. Positioning & PRD** | 1-loop JTBD, `<=4` tabs, Free vs Pro table, `docs/PRD.md` | `0.5d` | `0.5 – 1.0d` | Pre-structured `PRD_TEMPLATE.md` & `ProPolicy` patterns (`-0.5d`) |
| **2. Visual Design** | `design/prototype.html` (390pt Light/Dark), `.agents/skills/<app>-ui-design`, `AppTheme`, `generate_icon.py` | `0.5d` | `1.0d` | Ready `AppPageShell`, surfaces, `AppFlowLayout`, `prototype.html` (`-0.5d`) |
| **3. Bootstrap & Wiring** | `./scripts/bootstrap.sh` (zero-leak verified), XcodeGen targets, `.storekit`, KeyBox secrets | `0.25d` | `0.5d` | Eliminates 5-target XcodeGen/Widget/Share/Shortcuts/StoreKit setup (`-1.0d`) |
| **4. Core Domain & AI Build** | Domain views, SwiftData models, Poster Studio customization, Edge AI prompt + 150-case 7-judge ratchet | `2.5 – 3.75d` | `5.5 – 8.0d` | Pre-built `ProStore`, `ProPaywallView`, `SharePosterStudio`, `BackupService`, `appleJws.js`, `quota.js`, `eval_prompts.py` (`-1.5d`) |
| **5. 4-Layer QA, Council & YG** | `./scripts/verify.sh`, Code-Grounded Adversarial Council, `./scripts/verify_yg_device.sh`, visual audit | `0.5d` | `1.0 – 1.5d` | Solved `error 3` YG script + `SKTestSession` + `l10n_audit.py` (`-0.5d`) |
| **6. Packaging & Submission** | Blog legal pages, Worker deploy, ASC IAP territories, `1290×2796` framed PNGs, `release_archive.sh`, ASC attach | `0.5d` | `1.0d` | `generate_appstore_screenshots.py`, `release_archive.sh`, legal markdowns (`-0.5d`) |
| **7. ASO & Cold-Start Launch** | Zero-dup ASO + `promotionalText` + 100 Offer Codes + `indie-content-repurposer` 4-platform posts | `0.25 – 0.5d` | `0.5d` | `ASO_PACK_TEMPLATE.md` + `LAUNCH_AND_OFFER_CODES_TEMPLATE.md` (`-0.25d`) |
| **Total Idea → Launch** | **Complete Production App + Marketing + Ops Loop** | **`5.0 – 6.5d`** | **`10.0 – 14.0d`** | **`~4.5 – 4.75 days` saved per app** |
| **8. Continuous Ops** | Friday 5-KPI check (`kpi_report.py`), `--from-feedback` AI prompt hot-deploy, DM code reviews | `1 – 1.5h / wk` | `2h / wk` | Automated zero-SDK scripts & 4s Worker prompt deploy |

---

## 3. Top Hard-Won Engineering & Review Pitfalls Across the 4 Apps (Never Repeat)

1. **StoreKit 2 JWS Certificate Forgery & Guideline 3.1.2(c) Period Disclosure (`拾票 Pino`)**:
   - In Edge Workers, verifying `x5c` up to `APPLE_ROOT_G3_SHA256` alone is insufficient — always enforce `x5c.length === 3`, Apple StoreKit leaf OID `1.2.840.113635.100.6.11.1`, intermediate CA OID `1.2.840.113635.100.6.2.1` + `BasicConstraints(cA=true)`, and `expiresDate > now` on non-lifetime SKUs (`Server/src/appleJws.js`).
   - On Paywalls, always append dynamic billing period (`/月`/`/mo`, `/年`/`/yr`) in **both** the primary purchase CTA and renewal disclosure (`ProPaywallView`), and ship `.offerCodeRedemption` so DM Offer Codes redeem in-app.
2. **Apple Guideline 5.1.1(i) / 5.1.2(i) Third-Party AI Consent & Cold-Launch JWS Race (`回声英语` / `拾票`)**:
   - Always obtain 1-tap user consent (`ai.thirdPartyConsentGranted.v1`) disclosing that anonymized summaries are sent to the external AI provider before firing LLM calls.
   - Always wait for `proStore.hasCompletedInitialRefresh` on cold launch so paying Pro users never call `/review` with `jws == nil` and burn free-trial credits.
3. **Production Circuit-Breaker Self-DoS During 150-Case Prompt Evals (`拾票` / `日迹`)**:
   - Running `eval_prompts.py` (150–450 requests/run) against production without `X-Eval-Secret` (`EVAL_BYPASS_SECRET` via KeyBox) consumes `GLOBAL_DAILY_CIRCUIT_BREAKER` and locks out real users with `HTTP 429`. Always pass `EVAL_BYPASS_SECRET` or test against staging/`wrangler dev`.
4. **SwiftData + CloudKit Schema Crash & Extension `PrivacyInfo.xcprivacy` (`拾票` / `回声英语`)**:
   - When opting into CloudKit sync, `@Model` classes must have **zero `@Attribute(.unique)`**, **zero non-optional relationships**, and default values on all properties; disable CloudKit (`cloudKitDatabase: .none`) on unsigned Simulator runs.
   - Bundle `PrivacyInfo.xcprivacy` into **every** Widget and ShareExtension target (`project.yml`) to prevent `ITMS-91053` upload warnings.
5. **iOS 26 Liquid Glass Double-Capsule Chrome & Physical Device `error 3` (`拾票` / `日迹` / `毛豆漫行`)**:
   - Never wrap `ToolbarItem` buttons in custom `.background(..., in: Circle()/Capsule())` (use `SheetCloseToolbarItem`), never leave untinted `Toggle` switches or clipped horizontal pill rows, and always run YG builds with clean isolated `-derivedDataPath` + `CODE_SIGN_STYLE=Automatic` + `PROVISIONING_PROFILE_SPECIFIER=""` + `DEBUG_INFORMATION_FORMAT=dwarf` (`scripts/verify_yg_device.sh`).
6. **`SKTestSession` Bundle Resolution in Unit Tests (`拾票 Pino`)**:
   - Load `.storekit` configs via `Bundle(for: Self.self).url(forResource:withExtension:)` + `SKTestSession(contentsOf:)` rather than `SKTestSession(configurationFileNamed:)` (which looks in `Bundle.main` and returns 0 products when `.storekit` is bundled in the test target).
