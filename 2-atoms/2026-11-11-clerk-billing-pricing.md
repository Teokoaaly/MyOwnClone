---
id: 2026-11-11-clerk-billing-pricing
type: atom
certainty: solid
sources: [raw/articles/2026-11-11-clerk-pricing.md]
links: []
---
## Claim
Clerk Billing costs 0.7% of billing volume plus Stripe processing fees of 2.9% + $0.30 per transaction — all features are included for subscription billing (usage and per-seat billing coming no additional integration code, UI work, or webhook management required.

## Why It Matters
The 0.7% plus Stripe fees model means Clerk's effective cost is volume-dependent but eliminates the need to build and maintain custom billing infrastructure, making it attractive for apps migrating from custom payment solutions or evaluating against Stripe Billing's 2.9% + $0.30 without the additional 0.7% Clerk platform fee.

## [FRICTION]
> The billing page states \"0.7% of billing volume\" without clarifying whether this is gross revenue, net revenue after Stripe fees, or taxable amount — and \"Stripe 2.9% + Stripe transaction charge $0.30 + Clerk Billing 0.7%\" creates a compounding effect where the 0.7% is applied on top of the already-increased Stripe-inclusive total, but the docs do not specify the order of operations.