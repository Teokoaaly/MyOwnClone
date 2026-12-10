---
id: 2026-1206-aiven-dynamic-disk-sizing
type: atom
certainty: solid
sources: [sources/2026-12-06-www-aiven-io-904f367955.md]
links: ["[[2026-1202-aiven-extended-plan-feature-matrix]]", "[[2026-1102-aiven-sla-99-99-solo-desde-el-plan-startup]]"]
---

## Claim

Dynamic disk sizing — the ability to add or remove additional storage to meet growing business needs — is **not available** in the Free, Developer, and Hobbyist plans. It becomes **available at an additional cost** starting from the Startup plan and continues through Business and Premium.

## Why It Matters

Workloads with predictable, growing storage requirements must budget for a higher plan tier to enable dynamic disk sizing. Teams starting on Free/Developer/Hobbyist who anticipate needing expandable storage must plan an upgrade path, since storage capacity is fixed on lower tiers and only becomes adjustable once the Startup tier ($75/month) is reached. This gating influences the total cost of ownership calculation for long-running projects.

## [FRICTION]

N/A — No conflict detected with existing atoms. The feature-gating of dynamic disk sizing aligns with [[2026-1202-aiven-extended-plan-feature-matrix]] (which lists it as one of four plan-gated features) and [[2026-1102-aiven-sla-99-99-solo-desde-el-plan-startup]] (which establishes Startup as the entry tier for SLA and HA features). Both existing atoms describe the same tier progression from Free upward without contradiction.