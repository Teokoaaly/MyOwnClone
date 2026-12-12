---
id: 2026-12-10-clerk-mru-model
type: atom
certainty: solid
sources: [sources/2026-12-10-clerk-pricing.md]
links: ["[[2026-12-10-clerk-hobby-plan]]", "\"[[2026-12-10-clerk-pro-plan]]\""]
---
## Claim
Clerk bills on Monthly Revenue Units (MRU), not raw signups or MAU. A returning user counts toward MRU if they return at least 24 hours after signing up. The free tier includes 50,000 MRU per app. Additional MRUs are priced at $0.02/mo each (50K-100K), $0.018/mo each (100K-1M), $0.015/mo each (1M-10M), and $0.012/mo each (10M+). If returning users push past 50K MRUs, Clerk gives a one-month grace period before requiring Pro plan ($20/mo billed annually or $25/mo monthly) and published overage rates.

## Why It Matters
The MRU model aligns billing with actual engaged users rather than sign-up volume, which can benefit applications with high signup-to-activation conversion but lower retention. However, for applications with viral growth and strong retention, MRU costs can escalate quickly past the 50K free tier, making the Pro plan ($20/mo) the more predictable cost floor.

## [FRICTION]
> The 24-hour returning-user window creates a lag in cost visibility: a viral signup spike may not appear in the MRU bill for 24+ hours, potentially surprising finance teams. The one-month grace period after exceeding 50K MRUs delays the Pro plan requirement but creates a cost uncertainty window where the app runs on overage rates starting at $0.02/MRU/mo with volume discounts.