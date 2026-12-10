---
id: 2026-12-05-clerk-mru-pricing-tier
type: atom
certainty: solid
sources: [sources/2026-12-05-clerk-pricing.md]
links: [[2026-12-02-clerk-pro-plan], [2026-11-30-clerk-b2b-auth-addon]]
---
## Claim

Clerk's MRU (Monthly Retained User) pricing has four tiers after the included 50,000 threshold: 50,001–100,000 at $0.02/MRU/mo, 100,001–1,000,000 at $0.018/MRU/mo, 1,000,001–10,000,000 at $0.015/MRU/mo, and 10,000,001+ at $0.012/MRU/mo. The first 50,000 MRUs are included per application, and billing is calculated per app with volume discounts applying across tiers.

## Why It Matters

Cost predictability for growing applications depends on understanding these per-app tiers. An application with 200,000 retained users across two apps pays $0.018/MRU/mo for the 150,000 users beyond the first 50K per app, not a blended rate. The per-app calculation means multiple small apps can each stay in lower-cost tiers longer, while a single large app escalates through tiers more quickly. The volume discount structure rewards higher volume within each tier, reducing the effective per-MRU cost as retention scales.

## [FRICTION]

> The per-app MRU calculation creates ambiguity for organizations with consolidated billing or shared infrastructure: it is unclear whether MRU limits roll up across applications under a single organization or remain strictly partitioned per app, leaving cost estimation uncertain for multi-app deployments.

---