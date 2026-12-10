---
id: 2026-11-11-clerk-mru-pricing-model
type: atom
certainty: solid
sources: [raw/articles/2026-11-11-clerk-pricing.md]
links: []
---
## Claim
Clerk pricing is based on Monthly Retained Users (MRU), not traditional MAU — a user only counts as retained if they return to the app at least 24 hours after signing up, meaning one-time signups who never return do not count toward MRU billing, making effective cost lower than raw MAU comparisons suggest.

## Why It Matters
The MRU model protects apps with viral growth or heavy trial users from proportional cost increases, since billing only counts users who demonstrate retention, but requires monitoring since exceeding 50K MRUs triggers an automatic upgrade to Pro plan.

## [FRICTION]
> The 24-hour retention window creates a "first day free" grace period, but apps with mixed retention patterns (e.g., users returning at 12 hours vs 36 hours) may miscount retained users, and the grace period ends automatically after one month with no manual override.