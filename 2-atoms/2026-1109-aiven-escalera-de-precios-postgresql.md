---
id: 2026-1109-aiven-escalera-de-precios-postgresql
type: atom
certainty: solid
sources: [sources/2026-11-09-www-aiven-io-pricing.md]
links: ["[[2026-1104-aiven-el-marketplace-de-oracle-aparece-pero-la-faq-solo-nombra-tres]]", "[[2026-1102-aiven-sla-99-99-solo-desde-el-plan-startup]]"]
---

## Claim
Aiven offers six PostgreSQL plan tiers —Free ($0/month), Developer ($5/month), Hobbyist (starting at $12/month), Startup (starting at $75/month), Business (starting at $180/month), and Premium (starting at $270/month)— each with increasing resources: VM count (1→2→3), CPU (1→2-32→2-32), RAM (1GB→4-192GB→4-192GB), storage (1GB→8GB→80GB-11TB→80GB-11TB→80GB-11TB), and HA availability (Free/Developer/Hobbyist have no SLA; Startup adds 99.99% uptime; Business adds HA with failover; Premium adds a second standby node).

## Why It Matters
The plan hierarchy maps directly to workload maturity: Free for learning/demos, Developer for prototyping, Startup for lightweight production, Business for HA/throughput needs, and Premium for enterprise-grade performance with enhanced availability. This allows cost-conscious starting points with predictable upgrade paths.

## [FRICTION]
> [[2026-1102-aiven-sla-99-99-solo-desde-el-plan-startup]] documents the SLA boundary at Startup ($75/mo), confirming that the 99.99% uptime SLA first appears at this tier. The new atom extends the feature matrix but agrees with the existing SLA claim — both observe the same tier boundary.