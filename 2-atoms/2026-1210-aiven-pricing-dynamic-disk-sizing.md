---
id: 2026-1210-aiven-pricing-dynamic-disk-sizing
type: atom
certainty: solid
sources: [sources/2026-12-10-aiven-pricing.md]
links: ["[[2026-1210-aiven-pricing-plan-tiers]]", "\"[[2026-1206-aiven-dynamic-disk-sizing]]\""]
---

## Claim

Dynamic disk sizing — the ability to add or remove additional storage to meet growing business needs — is **not available** in the Free, Developer, and Hobbyist plans. It becomes **available at an additional cost** starting from the Startup plan and continues through Business and Premium.

## Why It Matters

Workloads with predictable, growing storage requirements must budget for a higher plan tier to enable dynamic disk sizing. Teams starting on Free/Developer/Hobbyist who anticipate needing expandable storage must plan an upgrade path, since storage capacity is fixed on lower tiers and only becomes adjustable once the Startup tier ($75/month) is reached. This gating influences the total cost of ownership calculation for long-running projects.

## [FRICTION]

N/A — No conflict detected with existing atoms. The feature-gating of dynamic disk sizing aligns with the plan-tier progression documented across the vault (e.g., [[2026-1206-aiven-dynamic-disk-sizing]] confirms it starts at Startup) and the [[2026-1210-aiven-pricing-plan-tiers]] atom. Both describe the same tier-gated feature without contradiction. The alignment actually reduces friction by providing a consistent expectation: storage scalability enters at the Startup threshold.

## 2026-12-10 — initial capture

Source: `sources/2026-12-10-aiven-pricing.md`. The feature matrix table lists "Dynamic disk sizing Available at an additional cost" with checkmarks in the Startup, Business, and Premium columns only. Free, Developer, and Hobbyist show no availability. This means storage is fixed at 1 GB (Free/Developer), 8 GB (Hobbyist), and cannot be dynamically adjusted without plan upgrade.
