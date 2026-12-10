---
id: 2026-1202-aiven-feature-matrix-postgresql
type: atom
certainty: solid
sources: [sources/2026-12-02-aiven-pricing.md]
links: ["[[2026-1031-aiven-postgresql-pricing]]", "[[2026-1029-render-postgres-pricing]]", "[[2026-1022-costes-por-categoria-tenant]]"]
---

## Claim

The following functions are included across all six Aiven PostgreSQL plans (Free through Premium): all networking costs included, seamless upgrade/downgrade between plans, one-click version upgrade, extensions (PostGIS, PL/v8, etc.), performance graphs, data encrypted on disk and network, real-time backups to a remote location, VPC peering in AWS, GCP, and Microsoft Azure, multiple logical databases per instance, and database forks. The two conditional exclusions are PITR (point-in-time recovery) and dynamic disk sizing.

## Why It Matters

Aiven's "all-inclusive" model is real in the functional layer, distinguishing it from service-specific vendors that gate connectors, audit logs, RBAC, or advanced security to higher tiers. For the vault, this matters because multiple logical databases per instance enable multi-tenancy on a single instance (compatible with the cost-by-category pattern [[2026-1022-costes-por-categoria-tenant]]), and database forks allow environment cloning at no extra cost. Contrast with Render's PostgreSQL where logical backups only exist in paid plans and storage scales at $0,30/GB: Aiven is more expensive in the base and more barato in las líneas satélite.

## 2026-12-02 — initial capture

Source: `sources/2026-12-02-aiven-pricing.md`. Ten features included across all six plans: networking included, seamless upgrade/downgrade, one-click version upgrade, extensions, performance graphs, encrypted disk and network, real-time backups, VPC peering (AWS/GCP/Azure), multiple logical databases, database forks. Connection pooling is present across all plans. Two features with plan-based gating: PITR (retention varies by plan) and dynamic disk sizing (available at additional cost from Startup upward).
