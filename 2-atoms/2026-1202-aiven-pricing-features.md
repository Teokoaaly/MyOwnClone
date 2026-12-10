---
id: 2026-1202-aiven-pricing-features
type: atom
certainty: solid
sources: [0-raw/2026-12-02-aiven-pricing.md]
links: ["[[2026-1202-aiven-pricing-all-inclusive]]", "[[2026-1202-aiven-pricing-plan-tiers]]"]
---

## Claim
Feature availability is plan-dependent: the Startup tier ($75/month) introduces the 99.99% uptime SLA, Business ($180/month) adds "high availability" with automatic failover, and Premium ($270/month) adds a second standby node; backup retention ranges from single backup (Free/Developer) to 30 days (Premium), connection pooling is limited to Premium, VPC peering is supported in AWS, GCP, and Azure across production plans, read-only replica access is standard, and PITR restore capability scales from single backup recovery to 30-day point-in-time recovery in Premium.

## Why It Matters
Production workloads requiring high availability, automated backups with long retention, and point-in-time recovery need the Business or Premium plans, while development or staging workloads can operate on lower tiers with feature constraints, directly correlating cost to operational reliability needs.

## [FRICTION]
> [[2026-1102-aiven-sla-99-99-solo-desde-el-plan-startup]] (escrita hace ~6 semanas basándose en capturas de noviembre 2026) afirma que el SLA de 99,99% de uptime **aparece por primera vez en Startup ($75/mes)**. Este átomo reconoce el mismo patrón en la captura del 2026-12-02: Startup incluye el SLA de 99.99% uptime, Business añade alta disponibilidad con failover automático, y Premium añade un segundo nodo standby. Ambas notas describen el mismo escalón de features — la diferencia es que esta nota la extrae de la captura de diciembre 2026 mientas la otra proviene de noviembre 2026 capturas. Ambas no pueden ser completamente correctas en el detalle temporal sin re-verificar contra nuevas capturas. Marcado para juicio humano, no auto-resuelto.