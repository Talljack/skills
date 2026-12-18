---
name: ios-indie-growth-playbook
description: >-
  Reusable indie iOS app monetization, growth, ASO, retention, cost-control, and App Store release playbook.
  Use when designing, upgrading, testing, or shipping an iOS app: StoreKit 2 subscription & free-trial paywall,
  Free vs. Pro feature differentiation, low-cost scheduled AI triggers & server rate limits,
  App Store review prompts & feedback diversion, onboarding & permission primers, JSON backup/restore,
  ASO & localization, cross-app promotion, viral share cards, and automated Release/ASC submission checklists.
---

# Indie iOS App Growth, Monetization & Release Playbook

Apply these 6 proven strategies when building, polishing, or shipping indie iOS utility/lifestyle apps for the China & global App Store.

## 1. StoreKit 2 Subscription & 7-Day Free Trial (Guideline 3.1.2 Compliant)
- **Pricing structure**: Prefer low-friction subscription-only plans (e.g., Monthly ¥5 / Yearly ¥28 with a **7-day free trial** on Yearly) over lifetime buyouts whenever the app has recurring cloud/AI costs.
- **Dynamic trial eligibility & live StoreKit pricing**: Never hardcode "Free Trial" copy or static prices (e.g., `¥68/年`) in badges/subtitles separate from `Product.displayPrice`. Always compute monthly equivalents (`item.price / 12`) and annual savings `%` directly from live StoreKit products, and check `await product.subscription.isEligibleForIntroOffer`:
  - Eligible: show `7 天免费试用` badge, CTA `免费试用 7 天 · 之后 ¥XX/年`, and explicit disclosure `"7 天免费试用，到期后将按 ¥XX/年自动续费，可随时在 Apple ID 订阅设置中取消"`.
  - Not eligible: hide trial badge and show savings badge + standard renewal disclosure.
- **Pricing contrast, marketing anchor & compliant strikethrough (Guideline 2.3.2 / 3.1.2)**: Treat **Monthly** as the price anchor and **Annual** as the conversion target (40%–65% off `12 × Monthly`, always showing monthly equivalent). Never fabricate fake "original" strikethrough prices; because each SKU allows only **one** `IntroductoryOffer` mode, pair **Monthly** with a multi-period `PAY_AS_YOU_GO` intro discount (`numberOfPeriods: 1–12`, dynamically reading `offer.displayPrice` & `offer.periodCount` for real `~~Standard~~ Intro` strikethrough) to lower entry friction, while keeping **Annual** on `FREE_TRIAL` (`7 days`) with a real `~~12×Monthly~~ Annual` strikethrough.
- **Regional tiering, launch marketing & margin floor**: Price by territory purchasing power rather than flat FX conversion (impulse-friendly launch pricing in CN vs. 2–3× higher US/EU tiers), and spotlight early-bird / free-trial campaigns via zero-review ASC `promotionalText` without hardcoding prices. For already-approved subscriptions, schedule global price changes via `POST /v1/subscriptionPrices` with a future `startDate` (`+2 days`) + `equalizations` (no binary review needed), and for AI/cloud apps, enforce server-side daily fair-use caps so even worst-case heavy annual users stay comfortably profitable.
- **Immediate activation & active-state UI**:
  - In `deliver(_ tx:)`, immediately unlock `isPro = true` for active verified transactions (do not wait for `currentEntitlements` lag before `tx.finish()`), and silently `finish()` already-expired Sandbox transactions so stale sync toasts never linger.
  - When `isPro == true`, **hide** the plan selector and sticky purchase button; show an active/trial status card with exact `expirationDate`, trial indicator (`tx.offer?.type == .introductory`), and a 1-tap `AppStore.showManageSubscriptions(in: scene)` button.
- **Verification**: Verify the full lifecycle (`eligible -> purchase -> isPro & isInFreeTrial -> !eligible -> refund/expire -> !isPro`) via `SKTestSession` unit tests.

## 2. Free vs. Pro Differentiation (Tool-First, Zero Marginal Cost)
- **Core rule**: Keep daily core recording/usage free and frictionless; gate **long-term history, high-aesthetic export templates, and power organization** behind Pro:
  1. **Multi-template visual sharing**: 1 classic free layout + 2 brand themes (with watermark); Pro unlocks 4–5+ editorial layouts, 6–8 curated themes, and watermark-free 3× Retina export (see Section 9 for the Share / Export Studio spec).
  2. **Depth of history & aggregation**: Free covers Daily / Last 7 Days; Pro unlocks Monthly/Yearly aggregated views, maps/rankings, and unlimited history browsing (explicitly reassure users that older data stays safely on-device).
  3. **Search, batch export & custom rules**: Free covers recent 7-day search (showing `"另有 N 条更早记录"` teaser), single-day export, and a small cap on custom rules (e.g., 5); Pro unlocks full history, batch export, and unlimited rules.
- **Consistent Pro Gate UX & Paywall Comparison**:
  - **Visible affordances (Icon-Only Crown in Compact Controls)**: In segmented controls, period pickers, and compact filter pills (e.g., `周 | 月 | 年 👑 | 自定义 👑`), ALWAYS use a clean icon-only golden crown (`Image(systemName: "crown.fill")`, 9–11pt amber/gold) beside the label—**NEVER** append text like `月·Pro`, `年·Pro`, or bulky `👑 PRO` pills inside compact segments (keeps pills balanced and scannable). Never hide Pro features completely or fail silently.
  - **Preview-then-gate**: Whenever possible (posters, layouts, aggregated maps), let free users **preview their own real data** with a frosted/banner teaser (`"正在预览 Pro 专属…"`), and trigger `ProPaywallSheet(highlightedFeature: <contextual reason>)` on export/unlock tap.
  - **Zero-bypass enforcement**: Always guard both the UI affordance AND the underlying action handler with `proStore.isPro` (never rely on UI hiding alone).
  - **Scannable Paywall comparison table**: Include a compact 2-column **Free vs. Pro** comparison card (4–5 concise rows, e.g., `单日·近7天` vs `月/年·无限`) plus a `"所有版本均免费包含"` reassurance note so users immediately see what they keep free and what Pro unlocks.
  - **Strong visual & interactive contrast (Free vs. Pro)**:
    - In comparison tables, visually elevate the **Pro column** (subtle brand-tinted column fill, bold primary text, accent checkmarks) while keeping the **Free column** muted secondary grey so value density reads at a glance.
    - Make locked vs. unlocked states unmistakable: Free sees frosted blur teasers, crown corner badges, and dynamic crown CTAs (`升级 Pro 导出此版式`); once Pro activates, **remove all crown icons / badges / blur overlays immediately** via reactive state (`withAnimation`) so the UI turns pure and frictionless, plus display a subtle `PRO` badge on the user's profile card. Keep paywall-lock test switches out of visible `#if DEBUG` Membership UI (drive them via launch arguments like `-PRO_PREVIEW_PAYWALL` in XCUITests instead).

## 3. Low-Cost Scheduled AI & Server Fair-Use Guardrails
- **Tool-first, AI as light polish**: Avoid high-frequency manual AI chat/logging loops that burn API margin. Prefer **scheduled once-daily automatic summary** (tied to an evening time like `21:30`, strictly max 1 auto call/day via local date-key deduplication + persistent cache).
- **Free trial hook**: Let free users experience 1–3 automatic daily summaries using server-side trial credits (badged `免费体验`), then transition the card into a Pro upgrade prompt once trial credits are spent.
- **Server-side fair-use caps**: Enforce per-account rate limits (e.g., `3/min`, `5/day`) and a daily global circuit breaker in the backend quota ledger so annual per-user AI cost stays capped well below subscription revenue.

### Zero-PII In-App AI Micro-Feedback Loop
- **Icon-first `👍 / 👎` bar**: Embed compact `hand.thumbsup` / `hand.thumbsdown` icon buttons inside AI recap and analysis cards — collapsed/hidden by default on compact home cards, and visible when expanded or on detail cards.
- **1-tap positive signal (`👍`)**: Sends `{ feature, persona, language, rating: "up" }` with zero PII and displays a subtle confirmation state.
- **Zero-friction negative tags (`👎`)**: Reveals 4 single-tap reason chips (`Inaccurate` / `Tone off` / `Too generic` / `Too long`) — zero free-text typing friction and zero user ledger/journal data sent.
- **Aggregate-only Durable Object backend**: Store only aggregate counters (`up`, `down`, `byPersona`, `byReason`, `byFeature`) in a Cloudflare Durable Object (`POST /ai/feedback`, `GET /ai/feedback/summary`) with **zero quota deduction**, feeding directly into the `app-ai-prompt-iterator` benchmark loop.

## 4. App Store Rating Prompts & Negative-Review Diversion
- **Trigger only at peak satisfaction**: Call `AppStore.requestReview(in: scene)` only after high-delight moments (e.g., successfully exporting/copying a poster, or reaching ≥3 active days).
- **Strict cooldown**: Enforce at least a **90-day** local cooldown (`UserDefaults`) and skip in UI test runs.
- **Profile support card**: Include both **Rate App** (`https://apps.apple.com/app/id<APP_ID>?action=write-review`) and **Send Feedback** (`mailto:` / support link) in Profile/Settings so frustrated users contact the developer privately instead of leaving 1-star App Store reviews.

## 5. New-User Retention & Anti-Churn Basics
- **3-Step Lightweight Onboarding**: Show only on truly fresh installs (no existing user data), always skippable and revisit-able from Profile:
  1. Value preview (3 crisp pillars)
  2. One-tap core system permissions with live checkmark feedback
  3. Evening reminder / habit trigger setup + local-only privacy promise
- **Data safety (anti-churn)**: Provide free **1-tap JSON Backup & Deduplicated Restore** (`.fileExporter` / `.fileImporter`) to eliminate device-upgrade/reinstall anxiety.
- **Home screen presence**: Pair core features with a clean small/medium glanceable widget (e.g., daily ring/summary) to drive organic daily opens.
- **Two-Track Bilingual In-App Guidance (`配置手册` vs. `使用贴士`)**:
  - **Strict boundary**: **Setup Manual (`配置手册`)** is strictly for **app configuration** (*"How do I configure this app once?"*); **Usage Tips (`使用贴士`)** is strictly for **practical usage & power tips** (*"How do I get more value out of this app every day?"*). Never mix setup boilerplate into tips or casual trivia into the setup manual.
  - **Full Chinese + English (`zh-Hans` & `en`) required**: Every title, summary, step bullet, pro note, category, search placeholder, FAQ, and accessibility label in both modules must ship with natural Simplified Chinese (`zh-Hans`) and English (`en`) copy.
  - **Setup Manual (`SetupGuideView`)**: Placed at the top of Settings/Profile with (1) a live readiness checklist reflecting real app/OS state (permissions, shortcuts/widgets, core preferences, lock/sync) + scroll-jump chips, (2) step-by-step config cards with direct action buttons into the target config views, and (3) expandable FAQs for OS/device quirks (e.g., iOS 26 Simplified Chinese `系统设置 → 无障碍 → 触控`).
  - **Usage Tips (`UsageTipsView`)**: Placed as a compact entry card in Profile/Explore (**never** crowding the primary home/capture screen), showing 1 rotating spotlight tip + a haptic **Next (`换一条`)** button, opening a searchable, categorized, bookmarkable (`UserDefaults`), and shareable tips library (20–30+ code-grounded practical tips — zero vaporware).
- **Bilingual iCloud Shortcuts & 1 → 2 Guided Setup** *(whenever the app supports Apple Shortcuts)*:
  - **1-tap iCloud share links (`zh-Hans` + `en`)**: Distribute shortcuts via separate Chinese & English Apple Shortcuts iCloud links (`https://www.icloud.com/shortcuts/...`) whose installed names match the app's localized copy (fallback to bundled `.shortcut` only before links are populated); route by active app language.
  - **Connected 1 → 2 setup card**: Always explain setup as **Step 1 (1-tap Add Shortcut, turns into `✓` once tapped)** → **Step 2 (bind to Action Button / Back Tap / AssistiveTouch / Control Center with exact pure-text OS path)**; never attach a misleading `openSettingsURLString` or private `App-Prefs:` jump button to system trigger paths.
  - **Setup Manual (`配置手册`) parity**: Always include Shortcuts 1-tap add (same bilingual iCloud link), trigger binding paths, and daily usage configuration as a dedicated step in `SetupGuideView`.

## 6. Pre-Submission Release Checklist (Privacy, Subscriptions, Server & Screenshots)
### App Store Pre-Submission Code Audit Gate（每次发版 / 提审前必查）
发版前必须做一次**代码级过审漏洞排查**（不能只凭“上一版已过审”跳过），重点核查 4 处：
1. **付费与订阅（2.1 / 3.1.1 / 3.1.2c）**：Paywall 商品加载与购买不得强依赖自建后端（断网/沙盒下须正常展示并可购买）；自动续费与取消披露须覆盖**全部订阅档位**（含无试用的月付及已用过试用的老用户，严禁仅写在 `if let trialDays` 内）；「恢复购买」真实可用；订阅退款或过期时本地权益须通过双源状态（`local || server`）正确撤销，防止只升不降。
2. **隐私与权限（ITMS-91053 / 5.1.1）**：凡调用 App Group `UserDefaults(suiteName:)`，主 App `PrivacyInfo.xcprivacy` 的 `NSPrivacyAccessedAPICategoryUserDefaults` 须同时声明 `CA92.1` 与 `1C8F.1`；`Info.plist` 权限说明具体且拒绝权限不卡死主流程；外部 AI 请求须有显式授权与数据范围说明。
3. **账号与删号（4.8 / 5.1.1v）**：基础功能支持免登录先用（有第三方登录须配 Sign in with Apple）；每次版本新增的所有本地持久化文件、`UserDefaults` 键前缀与缓存目录均已接入「清除数据」与「删除账号」全量销毁链路。
4. **完整性与防闪退（2.1）**：零 Debug 调试入口/占位文案/死按钮外泄，iPad 与小屏无裁切；用户输入 URL/媒体抓取采用流式限长防 OOM 并拦截私网地址，退页必清理临时录音与音频会话。

Run through this checklist before every App Store submission:
- **Privacy & Legal Links**:
  - Verify `Privacy Policy` and `Terms of Use (EULA)` links are visible and reachable directly from the Paywall footer and App Store metadata.
  - Ensure every `Info.plist` usage description (`Location`, `Health`, `Calendar`, `FamilyControls`, etc.) matches actual behavior and never claims off-device storage when data is local-only.
- **Subscription & StoreKit Parity**:
  - Confirm live App Store Connect prices and `Introductory Offer` (`ONE_WEEK` / `FREE_TRIAL`) are configured across key territories (`CHN`, `USA`, `HKG`, `TWN`, `JPN`, `SGP`, `GBR`, `CAN`, `AUS`) and match local `.storekit` test configs.
  - Verify `Restore Purchases` button is always accessible on the Paywall and `releaseType` (`AFTER_APPROVAL` vs `MANUAL`) is explicitly set.
- **Server Fair-Use & Production Deployment**:
  - Confirm backend rate limits (`per-minute`, `per-day`, and global daily circuit breaker) are actually deployed to production (not just committed locally), service is `active`, and public HTTPS endpoint responds cleanly.
- **App Store Screenshots & Visual Verification (Top-App Framed Composite)**:
  - **Composite framing like top App Store apps**: Instead of raw unframed screenshots, compose a cohesive 5–6 slide marketing set combining **clean brand-tinted canvas + bold top headline (≤10 CJK chars / ≤5 English words, readable at search-thumbnail size) + optional 1-line subtitle + real-device screenshot inside a crisp iPhone bezel mockup** (`1290×2796` or `1320×2868` for 6.7"/6.9", localized separately for `zh-Hans` and `en-US`).
  - **First 3 slides drive ~80% of search conversion** (visible inline in App Store search results):
    1. Core hero screen (instant value proposition, e.g., unified daily timeline / main dashboard)
    2. Visual wow-factor Pro feature (e.g., Month/Year aggregated footprint map + long-form poster)
    3. Multi-template share card / daily insight hook
    4–5. Home screen widgets / Live Activities + local-only privacy & 1-tap JSON backup
  - Capture source screenshots on a real device with populated, realistic data (zero loading spinners, zero debug/placeholder text, clean status bar) and visually inspect every final framed image before uploading to App Store Connect.

## 7. ASO, Localization & Organic Acquisition
- **No keyword duplication**: Split high-intent search terms cleanly across App Name (30 chars), Subtitle (30 chars), and Keyword field (100 chars) without repeating words.
- **Default bilingual (`zh-Hans` + `en-US`)**: Always localize UI and App Store metadata in both Chinese and English (and optionally `zh-Hant` / `ja`) to double cross-territory organic search indexing.
- **Promotional Text Banner (详情页顶部宣传横幅, ≤170 chars)**: Always populate App Store Connect's `promotionalText` in both `zh-Hans` and `en-US` (updatable anytime **without** a new binary review) to spotlight the 7-day free trial, flagship new features, or seasonal campaigns right above the description.
- **Offer Codes for launch**: Use App Store Offer Codes to seed early users on Xiaohongshu / Jike / X in exchange for honest feedback and early 5-star reviews.

## 8. Zero-Login First Use & Pre-Permission Primers
- **No forced login wall**: Unless core functionality requires an account, let users experience core value immediately on-device (Guideline 5.1.1 compliance and higher Day-1 retention).
- **Pre-permission primers**: Never fire multiple system permission dialogs on launch. Always explain the value in an in-app card first and trigger the system prompt only after the user taps "Enable".

## 9. Viral Share Cards & Cross-App Portfolio Promotion
### Multi-Layout & Multi-Theme Share / Export Studio (Free vs. Pro Differentiation)
- **Multi-archetype layouts × curated themes (≥4–6 distinct structures, not just color swaps)**:
  - **Free tier**: 1 classic default layout (e.g., thermal receipt / clean summary card) + 2 signature brand themes (1 light, 1 dark) + subtle brand watermark (`Made with <App>`).
  - **Pro tier**: 4–5+ editorial/collectible layouts (e.g., Boarding Pass, Swiss Magazine Cover, Bento Matrix, Minimal Ranked Index, 35mm Filmstrip) × 6–8 curated themes + **watermark-free 3× Retina PNG export**.
  - **Multi-platform aspect ratios & privacy**: Support `4:5`, `1:1`, `9:16`, and `16:9` plus a 1-tap **Privacy Mask** (`••••`) hiding sensitive figures/notes/addresses so users comfortably share real personal or financial stats.
- **Preview-then-gate (zero-bypass)**:
  - Let free users live-preview every Pro layout & Pro theme with their own real data (with a subtle `👑 Previewing Pro layout` pill), and gate every export action (`Share HD`, `Save to Photos`, `Copy Image`) behind a single `lockedForCurrentUser` guard that opens the contextual Paywall (`ProView(highlightedFeature: .sharePoster)`).
  - Use a balanced 3×2 `LazyVGrid` (avoid cramped horizontal pills) for 6 layouts in both the Share Studio and the Paywall's interactive live preview, and add explicit horizontal padding (`padding(.horizontal, 14)`) on dynamic CTA capsules so localized labels never touch edges.
- **Structured data export split**:
  - **Always Free**: Full JSON backup & restore (data sovereignty — never hold user data hostage) + current-period CSV / plain-text summary.
  - **Pro**: Full-history / multi-period CSV export, custom date ranges, and multi-ledger batch exports (guard both button affordance and export handler).

### Cross-App Portfolio Promotion
- **Cross-app portfolio section**: In Profile/Settings, add a clean, understated "More Apps by Developer" section linking to your other iOS apps on the App Store for zero-cost cross-promotion.
- **Post-Launch Portfolio & Profile Sync**: After every release, update your personal website app catalog (dedicated landing page + App Store / notarized macOS DMG CDN link) and bilingual GitHub Profile README (`README.md` + `README.zh-CN.md` + bio, preserving auto-stats anchors) so every launch compounds traffic across your portfolio.

## 10. Privacy-Friendly Analytics & Standardized Release Pipeline
- **Zero-bloat metrics**: Avoid heavy third-party analytics SDKs (no ATT prompt friction). Track 4 core KPIs via App Store Connect Analytics, Xcode Organizer crashes, and a minimal server usage script: **D1/D7 retention, trial start rate, trial-to-paid rate, and per-user AI/server cost**.
- **Repeatable iOS verification & release loop**:
  1. Manage project structure with `xcodegen`.
  2. Run `SKTestSession` tests covering the full trial → purchase → active → expire lifecycle.
  3. Run real-device UI acceptance tests and **visually inspect every screenshot** (reject spinners, truncation, or misaligned text).
  4. Archive Release build → export locally (`destination: export`) → upload via `xcrun altool --upload-app` (avoids Xcode direct-upload hangs) → attach build via App Store Connect API and set `releaseType: AFTER_APPROVAL` when ready.
- **Physical device launch error (`Developer App Certificate is not trusted` / `FBSOpenApplicationErrorDomain error 3`) on paid Apple Developer accounts**:
  - **Symptom**: `devicectl device install app` succeeds, but `devicectl device process launch` or `xcodebuild test` fails with `The application could not be launched because the Developer App Certificate is not trusted` / `invalid code signature, inadequate entitlements or its profile has not been explicitly trusted by the user`, yet **Settings → General → VPN & Device Management** shows no Developer App entry (paid Apple Developer accounts do not use manual certificate trust there).
  - **Root causes & immediate fixes (Mac-side, no phone taps needed)**:
    1. **Stale manual `PROVISIONING_PROFILE_SPECIFIER` in Debug**: A manually pinned profile (e.g., an older Development APNs profile) gets superseded or invalidated after Xcode regenerates an automatic `iOS Team Provisioning Profile: <bundle-id>`. Fix by switching Debug to `CODE_SIGN_STYLE = Automatic` with empty `PROVISIONING_PROFILE_SPECIFIER` (verify via `xcodebuild ... -allowProvisioningUpdates CODE_SIGN_STYLE=Automatic PROVISIONING_PROFILE_SPECIFIER=""` and persist in `project.yml` / `project.pbxproj`).
    2. **Stale `*.xctest` / `.dSYM` left inside `App.app/PlugIns/` or `UITests-Runner.app/PlugIns/`**: Running `xcodebuild test` or `build-for-testing` into the same `DerivedData` embeds test bundles and `.dSYM` directories into `PlugIns/`. Always use a separate clean `-derivedDataPath` for `devicectl device install app` (or delete `App.app` before rebuilding), and pass `DEBUG_INFORMATION_FORMAT=dwarf` to `xcodebuild test` on physical devices when `UITests-Runner` hits `FBSOpenApplicationErrorDomain error 3` so no `.dSYM` is bundled inside `PlugIns/`.
    3. **Fast isolation check**: Launch another app signed by the same Team on the device (`xcrun devicectl device process launch --device <UDID> <other.bundle.id>`). If it launches, the device certificate is fine and the issue is 100% the target app's provisioning profile or `PlugIns/`. Also pass `-collect-test-diagnostics never` to `xcodebuild test` so a launch error never hangs waiting for `devicectl diagnose`'s interactive `sudo Password:` prompt.

## 11. Native iOS UI, Interaction Craft & Multi-Device Adaptation
- **Follow the host app's design system first (no stock `Form`/`List` drift)**: Before building any new screen, sheet, or editor, inspect the project's existing theme tokens, card surfaces, hero styles, and button styles (and codify them in a project-level `*-ui-design` skill + `AGENTS.md` if missing). Never fall back to raw stock SwiftUI `Form {}` / `List {}` inside a custom-styled app.
- **Crafted modal forms & editors (zero raw stock `Form`)**: Even small modal editors (rename, budget, rule/filter, quick-add) must use the app's custom backdrop + `ScrollView` + grouped surface cards, 46–48pt custom rounded input fields (with quick-pick preset chips/grids where numeric/categorical), explicitly tinted `Toggle`s, icon-only `xmark` dismiss buttons, and a primary CTA pinned in `.safeAreaInset(edge: .bottom)`—never bare stock `Form {}` or unstyled system rows.
- **Hard visual anti-patterns (never ship)**:
  - **Untinted `Toggle` blobs**: Always set an explicit high-contrast `.tint(...)` on every `Toggle` (especially in dark/monochrome themes where a white accent turns ON toggles into solid white blobs).
  - **Clipped horizontal pill rows**: For 4–6 fixed presets (rates, plans, periods), use a balanced **2×2 or 3×2 `LazyVGrid`** with `.lineLimit(1).minimumScaleFactor(0.72)` instead of a horizontal `ScrollView` that slices the last item at the card edge.
  - **Stretched long-tail tag chips**: For variable-length tags/chips (cities, categories), use an intrinsic-width wrapping `Layout` (`FlowLayout`) or content-hugging `Capsule()` — never stretch short tags to full column/card width.
  - **Box-in-box clutter & missing hero padding**: Keep top period/category filters outside heavy nested cards; replace nested grey KPI sub-boxes with a single hairline-divided 3-column strip; always apply inner `.padding(16…18)` **before** clipped hero/glow background modifiers and use dark frosted pills (`Color.black.opacity(0.32)` + `.white`) for badges over bright glows; pin Save/Export CTAs in `.safeAreaInset(edge: .bottom)`.
  - **Orphan wraps, truncation, filler copy & dead-end empty states**: Guard hero titles against single-character wraps or `...` truncation (`.lineLimit(1).minimumScaleFactor(...)` + `.fixedSize(horizontal: true, vertical: false)` on trailing counters); omit unnecessary privacy/boilerplate footers on share posters; give filtered empty states a 1-tap escape button (e.g., switch to "All").
  - **iOS 26 Liquid Glass `ToolbarItem` hygiene**: Never wrap `ToolbarItem` buttons in custom `.background(..., in: Capsule()/Circle())` + `.buttonStyle(.plain)` (creates nested double-capsule/double-circle chrome on iOS 26 Liquid Glass) and never override `.foregroundStyle` on `.confirmationAction` with the app's own accent color (causes low-contrast same-color text on tinted glass); use native `ToolbarItem(placement: .confirmationAction / .cancellationAction)` buttons directly.
  - **Dense review/audit cards & single-CTA discipline**: For multi-select review lists (e.g., OCR/CSV import review), replace 51pt iOS `Toggle` switches with a compact custom circular checkbox `ToggleStyle` (preserving XCTest `switches` semantics), enforce `.lineLimit(1).minimumScaleFactor(0.8).fixedSize(horizontal: true, vertical: false)` on trailing amounts so decimals never wrap across lines, merge stacked warning lines into a single tappable chip callout, and keep **one** primary Save CTA pinned in `.safeAreaInset(edge: .bottom)` (never duplicate Save/Finish buttons across navbar, body card, and bottom bar).
  - **Visual inspection gate**: Always capture and visually inspect real-device screenshots (both empty and populated states) for every new or redesigned screen before reporting done.
- **Bottom sheets for options & filters**: Prefer native bottom sheets (`.sheet` with `.presentationDetents([.medium, .height(...)])` and `.presentationDragIndicator(.visible)`) over full-screen pushes or clunky inline dropdowns for option pickers, duration/date filters, quick actions, and paywalls—keeps single-hand thumb reach effortless.
- **Icon-first buttons**: Prefer clean icon-only buttons (SF Symbols + descriptive `.accessibilityLabel`) wherever the icon unambiguously conveys the action (close, back, share, filter, add, delete, edit, fit-route, play/pause). Avoid stacking verbose text pills; add short text only when an icon alone would be ambiguous.
- **Typography & surface hierarchy**: Use `.monospacedDigit()` on all times, prices, durations, and metrics; enforce a clean 3-level hierarchy with `.lineLimit(1)` + `.minimumScaleFactor(0.8)` on compact labels. Use warm-paper background + crisp elevated cards with subtle `0.5pt` borders in Light Mode and stepped dark greys in Dark Mode instead of harsh dividers.
- **Visual restraint & progressive disclosure**: Keep at most **one** primary brand accent per screen for the main CTA; never stack multiple loud promotional banners; tuck infrequent settings into secondary views or `DisclosureGroup`.
- **Interactive migration & export guides**: Replace static read-only "supported apps" badges on import/migration screens with a tappable app grid that expands inline 3-step export instructions + a 1-tap "Import file now" CTA, while keeping primary OCR/file import tiles visible above the fold.
- **Optimistic feedback & native gestures**: Reflect saves/toggles immediately with `.sensoryFeedback`, use sized skeletons/fades for async content (never infinite spinners), guard destructive actions with `.confirmationDialog`, and support native `.swipeActions`, pinch-to-zoom media, Live Activities, and App Intents where natural.
- **Multi-device & responsive adaptation**:
  - **Small iPhones (SE / mini)**: Never hardcode fixed pixel widths that overflow `375pt`; wrap horizontal button rows or use `ViewThatFits` / adaptive grids, and verify zero text clipping at default & larger Dynamic Type sizes.
  - **Large iPhones, iPhone Duo (Foldable) & iPad**: Set `UIRequiresFullScreen = false` and `UIApplicationSupportsMultipleScenes = true`; constrain main content columns with `.frame(maxWidth: 620…660)` centered on unfolded/wide screens; test narrow foldable cover screens (~`376pt` usable width beside the status rail, e.g., `simctl io <UDID> screenshot --display=1`) for single-line truncation; always respect Dynamic Island, notch, and floating TabBar safe areas.
  - **Swift `Decimal` percentage pitfall**: Never convert a repeating `Decimal` division (38 fractional digits, e.g. `166.5 / 8500 * 100`) with `NSDecimalNumber(decimal:).intValue`—it overflows to `0`. Always convert via `Int((NSDecimalNumber(decimal: ratio).doubleValue * 100).rounded())`.
  - **Dynamic Type & Landscape**: Switch tight horizontal rows to vertical stacks when `dynamicTypeSize.isAccessibilitySize`, and ensure modal sheets remain scrollable on compact heights and landscape orientations.

## 12. Offline Resilience, Graceful Downgrade & Safe Upgrades
- **Offline-first & zero infinite spinners**: Core browsing and logging must work 100% offline (subway/airplane mode) without blocking error alerts; map snapshots, AI calls, and StoreKit fetches must gracefully fall back to cached or local visuals on failure.
- **Graceful downgrade on Pro expiration**: When a user cancels or expires Pro, **never delete or lock out their historical data or backup capability**—only revert view-depth boundaries (e.g., 7-day window) while reassuring them their full archive stays safely on-device whenever they return.
- **Zero-loss upgrades & lightweight What's New**: Give every new SwiftData/CoreData model field a default value, verify over-the-top upgrades on a real device with populated legacy data before shipping, and optionally show a concise 3-bullet "What's New" sheet once after major updates.
- **Cold-launch async status hydration (zero flicker)**: `FamilyControls.AuthorizationCenter.shared.authorizationStatus` (XPC) and StoreKit `Transaction.currentEntitlements` resolve asynchronously on cold start — observe `$authorizationStatus` and hydrate UI from last-known approved state (reconciled immediately with live system status) so authorized/Pro users never flash "Enable" banners or "Free Trial" badges.
- **Server-driven daily tips & guides (zero-release hot-reload)**: Never ship in-app daily tips or editorial guides as static-only Swift arrays. Back them with a lightweight public JSON endpoint (`GET /v1/driving-tips` or `/v1/tips`, hot-reloaded on the server by file `modTime` without restart), cache locally in `UserDefaults`, merge by `id` (prepend new items, override matching built-in IDs), and fall back seamlessly to bundled offline tips when offline.
