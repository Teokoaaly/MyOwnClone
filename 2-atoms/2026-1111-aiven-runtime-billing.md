---
id: 2026-1111-aiven-runtime-billing
type: atom
certainty: solid
sources: [sources/2026-11-11-aiven-pricing.md]
links: []
---

## Claim

Aiven Runtime bills like every other Aiven service: an hourly rate for the plan, starting when the app is created and running until powered off or deleted. There is no separate charge for build time or idle periods. Billing will move to usage-based, including active app runtime plus applicable storage and network egress costs. Application plans can be changed later directly in the Aiven Console.

## Why It Matters

Cost is predictable based on runtime hours — no build-time charges or idle-period fees. The planned shift to usage-based billing (active runtime + storage + egress) means costs will scale with actual consumption rather than flat hourly rates. Teams can scale plans up or down in the Console without needing to delete and recreate services.

## [FRICTION]

> No direct friction references needed — this is a standalone billing mechanism atom. It complements the all-inclusive pricing atom ([[2026-1111-aiven-pricing-vs-hyperscalers]]) by describing how the hourly rate model applies to runtime services specifically.