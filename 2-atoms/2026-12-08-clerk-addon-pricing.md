---
id: 2026-12-08-clerk-addon-pricing
type: atom
certainty: solid
sources: [sources/2026-12-08-clerk-pricing.md]
links: ["[[2026-1101-clerk-addon-b2b-85-o-100-por-mes]]", "[[2026-12-06-clerk-mru-billing]]"]
---

## Claim

Clerk's add-on pricing is: B2B Authentication $100/mo ($85/mo billed annually) per app, with additional $1/mo each beyond the first; Protect is included free in all plans with 10,000 free protection checks per month, then $0.002 per check above that threshold; Administration is $100/mo ($85/mo billed annually) with unlimited impersonations; Billing is 0.7% of billing volume with no upfront costs, including unified user and subscription data, prebuilt pricing pages, and feature gating; additional SSO connections cost $75/mo each starting January 1, 2027, and directory sync billing begins on the same date at $75/conn annually.

## Why It Matters

The add-on cost structure determines the total cost of ownership beyond the base plan tier. B2B Authentication at $100/mo is a fixed cost per application, while Protect's per-check pricing ($0.002 above 10K free monthly) can vary significantly based on application traffic and security needs. The 0.7% Billing fee on billing volume is competitive compared to typical payment processor fees (Stripe 2.9% + $0.30), and the January 2027 price increase for SSO and directory sync introduces a forward-looking cost consideration for growing teams. For businesses with high SMS usage, the $0.01 per SMS in US/CA (market rate international, no published price) from the base pricing also factors into total cost.

## [FRICTION]

> [[2026-1101-clerk-addon-b2b-85-o-100-por-mes]] states B2B Authentication is $100/mo ($85/mo annual) per app with additional $1/mo each — this atom's claim is identical and no contradiction exists; both document the same pricing from the same source category. The prior atom may have omitted the "per app" scoping, but this atom makes it explicit.

> [[2026-1101-clerk-protect-10000-checks-gratis-002-por-check]] describes Protect's 10,000 free per month then $0.002 per check pricing — this atom's claim is fully consistent and no contradiction exists. Both describe the identical per-check pricing model for protection checks beyond the free tier.

> [[2026-1101-clerk-billing-07-por-ciento-encima-de-stripe]] states Billing is 0.7% of billing volume — this atom's claim is fully consistent and no contradiction exists. Both describe the same billing fee percentage.

> [[2026-12-06-clerk-mru-billing]] defines MRU retention and billing thresholds — this atom addresses add-on pricing entirely separate from MRU billing, so no friction; the prior atom focuses on how retained users drive MRU counts, while this atom covers add-on cost structure.