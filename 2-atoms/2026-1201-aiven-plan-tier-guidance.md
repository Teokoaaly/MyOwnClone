---
id: 2026-1201-aiven-plan-tier-guidance
type: atom
certainty: solid
sources: [sources/2026-12-01-aiven-pricing.md]
links: ["[[2026-1102-aiven-sla-99-99-solo-desde-el-plan-startup]]", "[[2026-1104-aiven-el-marketplace-de-oracle-aparece-pero-la-faq-solo-nombra-tres]]"]
---

## Claim
Aiven maps plan types to workload stages: Free for learning/demos/tutorials, Developer for affordable non-production prototyping, Startup for lightweight production staging, Business for production workloads where high availability and greater throughput matter, and Premium for enterprise-grade work optimized for performance, speed, and availability.

## Why It Matters
The plan guidance table explicitly maps environments and workloads to recommended plan types. A developer experimenting with PostgreSQL does not need the same availability, backup retention, capacity, and support as a bank running Kafka for critical production workloads. Selecting the right plan type avoids over-provisioning while ensuring the necessary features (SLA, HA, backup retention, connection pooling) are available for the workload's maturity stage.

## [FRICTION]
> N/A — No conflict detected. This claim extends the plan tier progression established in [[2026-1102-aiven-sla-99-99-solo-desde-el-plan-startup]] (which documents the SLA entry point at Startup) and the marketplace purchasing options in [[2026-1104-aiven-el-marketplace-de-oracle-aparece-pero-la-faq-solo-nombra-tres]], without contradicting either. Both existing atoms describe the same plan hierarchy from Free upward.
