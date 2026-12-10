---
id: 2026-11-07-clerk-billing-addon
type: atom
certainty: solid
sources: [raw/articles/2026-11-07-clerk-pricing.md]
links: []
---
## Claim
The Billing add-on is included in all plans and charges 0.7% of billing volume. Stripe integration carries 2.9% + Stripe transaction charge of $0.30 per transaction, while Clerk Billing is 0.7% only. All features are included for subscription billing (usage and per-seat billing coming no prior integration code, UI work, or webhook management required. Unified user and subscription data, billing-aware authorization for plan-based access control and feature gating, and prebuilt components for pricing pages and customer self-service subscription management.

## Why It Matters
Clerk Billing eliminates the need to build and maintain payment integration code — the 0.7% fee is competitive versus Stripe's 2.9% + $0.30, and the unified data model reduces operational overhead for subscription management.

## [FRICTION]
> The billing comparison states "0.7% of billing volume" for Clerk vs "2.9% + Stripe transaction charge $0.30" for Stripe, but does not clarify whether the 0.7% is on top of Stripe's fees or instead of them — this ambiguity affects cost calculations for applications using Stripe as the payment processor.

---