---
name: saas-stripe-billing-loop
description: >-
  Implement and verify a complete, production-safe Stripe (and optional Creem/MoR) payment loop for
  Next.js + Supabase SaaS apps: authenticated /api/checkout with dynamic price_data fallback,
  idempotent 5-event webhooks with Lifetime protection, active Billing Portal configuration,
  auto-cancel subscriptions on account deletion, and live smoke-test verification.
  Use when adding payments, subscriptions, one-time boosts, billing portals, or auditing Stripe
  integration on any web SaaS.
---

# SaaS Stripe Billing Loop (Next.js + Supabase 生产级支付闭环)

Ship all 5 pieces of a real SaaS payment loop in one vertical slice — never ship a "demo checkout" or half-wired webhook.

---

## 1. SKU Catalog & Authenticated `/api/checkout`
- Define a single server-side `SKU_CATALOG` (`monthly`, `yearly`, `lifetime`, optional one-time add-ons like `sponsor_week`, `boost`, `dfy_submit`) with clear price anchoring (`$5/mo` < `$29/yr` < `$39–$49 Lifetime`).
- **Enforce `401` Auth** for every account-bound SKU (`monthly | yearly | lifetime | boost`) and **verify resource ownership** (e.g. `productId` belongs to `userId`). Never allow anonymous checkout to create an order with `user_id: null`.
- Support fixed `STRIPE_PRICE_*` env vars when present, and **automatically fall back to dynamic `price_data`** so price updates take effect immediately without manual Stripe product creation.
- Record a `pending` row in Supabase `orders` before returning `checkoutUrl`, and pass full metadata (`orderId`, `sku`, `userId`, `username`, `productId`, `slotId`).
- Client `401` handling: automatically dispatch `open-auth` modal + show clear inline message.

## 2. Idempotent 5-Event Webhook (`/api/webhooks/stripe`)
- Create a **dedicated Webhook Endpoint per live domain** (`https://<domain>/api/webhooks/stripe`) with its own `STRIPE_WEBHOOK_SECRET`.
- Listen to all 5 events:
  1. `checkout.session.completed`
  2. `invoice.payment_succeeded`
  3. `invoice.payment_failed`
  4. `customer.subscription.updated`
  5. `customer.subscription.deleted`
- **Idempotency Guard**: at the top of `fulfillPaidOrder()`, return early if `orders.status === "paid"` so Stripe retries never double-fulfill.
- **Lifetime Buyer Protection**: in `customer.subscription.deleted` / `updated`, always chain `.neq("plan", "lifetime")` so canceling a subscription never downgrades a Lifetime buyer.

## 3. Customer Billing Portal (`/api/billing/portal`)
- Before launch, verify via `stripe.billingPortal.configurations.list()` that at least 1 **active default configuration** exists in live mode!
- If empty, create one via API with `invoice_history`, `payment_method_update`, `subscription_cancel (mode: "at_period_end")`, legal URLs (`/privacy`, `/terms`), and `default_return_url` (`/dashboard`).

## 4. Account Deletion Safety (`/api/account/delete`)
- Before deleting a user's `profiles` row or auth user, query Stripe for all subscriptions under their `stripe_customer_id` with status `active | trialing | past_due` and call `stripe.subscriptions.cancel(sub.id)` server-side. Never leave zombie recurring charges.

## 5. Live End-to-End Smoke Verification
- Verify live without charging a card:
  1. Confirm `STRIPE_SECRET_KEY` is `sk_live_` and `acct.charges_enabled === true`.
  2. Create a live Checkout Session for each core SKU via Stripe SDK and immediately call `stripe.checkout.sessions.expire(session.id)`.
  3. Confirm live `POST /api/checkout` without cookies returns `401`, and `POST /api/webhooks/stripe` with bad signature returns `400` (not `503`).
