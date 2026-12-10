---
id: 2026-12-02-clerk-billing
type: atom
certainty: solid
sources: [sources/2026-12-02-clerk-pricing.md]
links: [["2026-12-02-clerk-hobby-free"], ["2026-12-02-clerk-pro-plan"], ["2026-12-02-clerk-business-plan"], ["2026-12-02-clerk-enterprise"]]
---
## Claim

Billing is charged at 0.7% of billing volume across all plans. Stripe processes payments at 2.9% + $0.30 per transaction. Clerk Billing provides unified user and subscription data, billing-aware authorization for plan-based access control and feature gating, prebuilt components for pricing pages and customer self-service subscription management, and supports subscription billing including per-seat plans (usage-based billing coming soon). No payment integration code, UI work, or webhook management is required.

## Why It Matters

Clerk Billing eliminates the need to build and maintain payment integration code, UI, and webhook management. The unified user and subscription data simplifies billing operations, while billing-aware authorization enables plan-based feature gating without custom implementation. Prebuilt components for pricing pages and customer self-service subscription management reduce time-to-market for billing functionality. The 0.7% Clerk fee plus standard Stripe fees (2.9% + $0.30) represent the total cost of payment processing.

## [FRICTION]

> The 0.7% Clerk fee on top of Stripe's 2.9% + $0.30 per transaction represents an additional cost layer that may not be immediately apparent to teams evaluating total cost of ownership. Billing-aware authorization for plan-based access control, while powerful, may create complex dependency logic if feature gates need to be adjusted frequently. The transition from subscription billing to usage-based billing (coming soon) creates uncertainty for organizations planning long-term cost models. Prebuilt components for pricing pages, while convenient, may not match custom brand aesthetics, requiring additional CSS customization. Unified user and subscription data, while beneficial, creates a single point of failure if the Clerk billing system experiences downtime.

---