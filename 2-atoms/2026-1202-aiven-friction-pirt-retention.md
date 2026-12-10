---
id: 2026-1202-aiven-friction-pirt-retention
type: atom
certainty: solid
sources: [sources/2026-12-02-aiven-pricing.md]
links: []
---

## Claim

PITR (point-in-time recovery) retention varies significantly across Aiven plans, creating upgrade pressure for workloads needing longer backup retention. Free, Developer, and Hobbyist provide only single backup for disaster recovery. Startup offers 2 days, Business extends to 14 days, and Premium provides 30 days. Each tier upgrade represents both a cost increase and a capability jump.

## Friction

The significant variation in PITR retention (single backup → 2 → 14 → 30 days) across the price gradient ($0 → $5 → $12 → $75 → $180 → $270) creates a natural upgrade path that, while logical, pressure-test budgets. Workloads starting on Free or Developer with minimal PITR needs may find themselves urgently migrating to Startup ($75/month) if 2-day retention proves insufficient, representing a >6x cost increase. The lack of clear guidance on required retention makes it difficult to select the right tier upfront.

## 2026-12-02 — initial capture

Source: `sources/2026-12-02-aiven-pricing.md`. PITR retention: Free/Developer/Hobbyist = single backup only. Startup = 2 days. Business = 14 days. Premium = 30 days. The step-up from 2→14→30 days across the $75→$180→$270 price range creates upgrade pressure for retention-sensitive workloads.
