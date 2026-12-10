---
id: 2026-12-01-auth0-pricing
type: atom
certainty: solid
sources: [sources/2026-12-01-auth0-pricing.md]
links: ["[[2026-11-30-auth0-free-plan]]", "[[2026-11-30-auth0-essentials]]"]
---

## Claim

Auth0's pricing is per-Monthly Active User (MAU) with volume-based tiers, where cost scales with the number of monthly active users rather than per-user seats. Plans range from Free (up to 25,000 MAU) through Essentials ($35/mo, 500 MAU), Professional ($240/mo, 500 MAU), to Enterprise (custom pricing). Each tier is "billed at the next tier up" when MAU thresholds are exceeded. Additionally, Auth0 offers AI Identity for B2B & Commerce, Fine-Grained Authorization, Attack Protection, and Private Cloud deployment models (Public Cloud, Basic, Performance, Performance Plus).

## Why It Matters

Per-MAU pricing fundamentally differs from per-seat models: costs compound with authentication frequency per user rather than user count alone. For products with high auth events per user, Auth0 can become more expensive than per-seat alternatives. The tiered structure creates a migration path from Free → Essentials → Professional → Enterprise, but the "next tier up" billing means exceeding a MAU threshold triggers an immediate price jump. This friction is relevant when comparing against per-seat dominance models validated in `costes-por-categoria-tenant`. The new AI Identity and Fine-Grained Authorization features extend the platform's value beyond basic authentication into agentic AI security and granular access control.

## [FRICTION]

> [[2026-1031-auth0-pricing]] afirma que el modelo de Auth0 es "per-authentication-event con volúmenes basados en eventos", donde el costo escala con el número de transacciones de autenticación en lugar de por asientos de usuario. Este átomo (2026-12-01-auth0-pricing) documenta que el modelo real es per-MAU (Monthly Active Users), donde el costo escala con usuarios activos mensuales. Ambas no pueden describir completamente el modelo de pricing de Auth0 simultáneamente — el modelo per-MAU es el modelado en [[2026-1022-costes-por-categoria-tenant]] y el presente átomo. Marcado para juicio humano, no auto-resuelto.