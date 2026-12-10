---
id: 2026-12-03-aiven-pricing-postgresql-features
type: atom
certainty: solid
sources: [sources/2026-12-03-aiven-pricing.md]
links: ["[[2026-12-03-aiven-pricing-plan-tiers]]", "[[2026-12-03-aiven-pricing-cloud-region-constraints]]", "[[2026-12-03-aiven-pricing-support-tiers]]"]
---
## Claim
PostgreSQL feature availability across Aiven's 6 pricing tiers varies significantly: Free and Developer plans offer single backup only with no PITR retention, Hobbyist retains the single backup pattern, Startup adds 2-day PITR, Business adds 14-day PITR, and Premium adds 30-day PITR. High availability progresses from absent (Free/Developer/Hobbyist) to 99.99% (Startup) to business-high-availability (Business) to HA with standby node (Premium). Read-only replica access becomes available from Startup onward. Dynamic disk sizing is unavailable below Startup and costs extra from Startup upward. Connection pooling is present across all plans.

## Why It Matters
PITR retention and HA requirements are the primary drivers of plan selection for production workloads. A bank running critical PostgreSQL needs the 30-day PITR and standby node of Premium, while a developer experimenting can use Free. The incremental feature gating creates natural upgrade paths but also means costs rise sharply when HA and long-term backup retention are required.

## [FRICTION]
PITR retention varies significantly across plans (single backup only → 2 days → 14 days → 30 days), creating upgrade pressure as workloads mature and data recovery needs grow. Free and Developer plans cannot select specific cloud or region, limiting where PostgreSQL can be deployed despite connection pooling being available everywhere.

---