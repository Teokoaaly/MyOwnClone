---
id: 2026-1111-aiven-postgres-sla-backup-retention
type: atom
certainty: solid
sources: [sources/2026-11-11-aiven-pricing.md]
links: ["[[2026-1102-aiven-sla-99-99-solo-desde-el-plan-startup]]", [[2026-1109-aiven-escalera-de-precios-postgresql]]]
---

## Claim

SLA and backup retention increase with plan tier: Free offers single backup only for disaster recovery; Developer and Hobbyist share single backup only for disaster recovery; Startup provides 2-day retention; Business offers 14-day retention; Premium provides 30-day retention. High availability progresses from none (Free/Developer/Hobbyist) to automatic failover (Business) to a second standby node (Premium).

## Why It Matters

Backup retention directly impacts recovery point objectives. Development and prototyping workloads can rely on single backups, while production workloads requiring disaster recovery should use at least the Startup tier (2 days). Enterprises with strict RSLAs should select Business (14 days) or Premium (30 days) for adequate data protection.

## [FRICTION]

> [[2026-1102-aiven-sla-99-99-solo-desde-el-plan-startup]] notes that the 99.99% SLA first appears at Startup, which aligns with this atom's observation that HA first appears at this tier. [[2026-1109-aiven-escalera-de-precios-postgresql]] confirms the same tiered retention progression (1→single→2 days→14 days→30 days). Both atoms reinforce the same structure without contradiction.