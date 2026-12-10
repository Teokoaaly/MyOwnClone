---
id: 2026-12-06-clerk-mru-billing
type: atom
certainty: solid
sources: [sources/2026-12-06-clerk-com-7d9e2e6a67.md]
links: ["[[2026-11-11-clerk-retention-periods]]", "[[2026-12-01-auth0-pricing]]"]
---

## Claim

Clerk pricing is based on Monthly Retained Users (MRU), not traditional MAU. A user counts as retained when they return at least 24 hours after signing up, so users who sign up and never return are not billed. This means MRU is often lower than raw MAU, especially for apps with many one-time signups or trial users, making Clerk's effective cost lower than a simple MAU-to-MAU comparison would suggest. A monthly retained user is defined as a user who returns to the app in a given month at least 24 hours after signing up. Clerk's First Day Free policy means a user's first 24 hours never count toward MRU billing.

## Why It Matters

For apps with high trial signups but low ongoing engagement, shorter retention windows (Hobby's 1 day) reduce MRU counts. For apps with broad user bases, longer windows (Business's 30 days) more accurately count committed users but increase billing exposure since nearly all returning users fall within the 30-day window. The 24-hour retention counting threshold combined with varying window lengths (1/7/30 days) creates a compounding effect that affects MRU counts differently depending on app engagement patterns.

## [FRICTION]

> [[2026-11-11-clerk-retention-periods]] affirms that retention periods differ by plan (Hobby: 1 day, Pro: 7 days, Business/Enterprise: 30 days) and that a user is counted as retained only if they return 24+ hours after signing up. This atom's MRU billing model uses the identical 24-hour threshold — both descriptions describe the same mechanic from different angles (retention window determination vs. billing unit definition). No contradiction exists; the prior atom focuses on how long a user must stay to be "retained," while this atom explains how that retained count drives MRU billing.
