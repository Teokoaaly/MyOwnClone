---
id: 2026-12-06-clerk-mru-overages
type: atom
certainty: solid
sources: [sources/2026-12-06-clerk-com-7d9e2e6a67.md]
links: ["[[2026-11-11-clerk-retention-periods]]", "[[2026-12-01-auth0-pricing]]"]
---

## Claim

Clerk uses MRU-based overage pricing above the 50,000 included monthly retained users per app. The tiered rates are: 50,001–100,000 MRUs at $0.02/MRU/mo, 100,001–1,000,000 MRUs at $0.018/MRU/mo, 1,000,001–10,000,000 MRUs at $0.015/MRU/mo, and 10,000,001+ MRUs at $0.012/MRU/mo. Volume discounts apply at each tier. These overage rates apply per app, and every plan (Hobby through Enterprise) gets 50,000 included MRUs per app before overage charges begin.

## Why It Matters

Once a user base exceeds 50K MRUs, the plan must upgrade to Pro ($20/mo billed annually) or pay published overage rates. For apps with viral growth, the per-MRU cost drops at higher tiers, softening the bill. A spike of sign-ups only counts toward the MRU bill for users who return at least 24 hours after signing up, and Clerk provides a one-month grace period after exceeding 50K MRUs before requiring a plan upgrade.

## [FRICTION]

> [[2026-11-11-clerk-retention-periods]] establishes that Hobby's 1-day retention window reduces MRU counts for apps with high trial signups but low ongoing engagement, while Enterprise's 30-day window means nearly all returning users count toward MRU billing. This atom's overage tiers operate on the same counted MRU population — the 1/7/30-day retention windows directly determine how many users fall into each overage tier. The compounding effect is that shorter retention windows benefit apps with many one-time signups, while longer windows increase billing exposure for apps with broad user bases.
