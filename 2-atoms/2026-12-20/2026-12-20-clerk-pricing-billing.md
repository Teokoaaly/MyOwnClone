---
id: 2026-12-20-clerk-pricing-billing
type: atom
certainty: tentative
sources: [sources/2026-12-20-pricing-free-up-to-50k-users-plans-from-0-mo-9.md]
links: ["[[2026-12-02-clerk-billing]]", "[[2026-12-10-clerk-pro-plan]]"]
---

## Claim
Clerk billing is 0.7% of billing volume.

## Why It Matters
Clerk Billing charges 0.7% of billing volume across all plans, in addition to standard Stripe processing fees of 2.9% + $0.30 per transaction. Clerk Billing provides unified user and subscription data, billing-aware authorization for plan-based access control and feature gating, prebuilt components for pricing pages and customer self-service subscription management, and supports subscription billing including per-seat plans (usage-based billing coming soon). No payment integration code, UI work, or webhook management is required. The 0.7% Clerk fee plus standard Stripe fees (2.9% + $0.30) represent the total cost of payment processing.

## [FRICTION]
No friction identified. The 0.7% Clerk billing fee on top of Stripe's 2.9% + $0.30 per transaction is consistently documented across all captures in the vault (e.g., [[2026-12-02-clerk-billing]]). The billing-aware authorization feature and prebuilt pricing page components are documented without contradiction. The transition to usage-based billing (coming soon) creates some uncertainty for long-term cost modeling, but the 0.7% fee itself is stable and well-established.