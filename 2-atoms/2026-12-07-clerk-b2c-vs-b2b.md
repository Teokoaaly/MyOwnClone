---
id: 2026-12-07-clerk-b2c-vs-b2b
type: atom
certainty: tentative
sources: [sources/2026-12-07-clerk-pricing.md]
links: ["[[2026-1104-clerk-compara-con-auth0-con-cifras-b2c-que-el-vault-mide-como-b2b]]", "[[2026-12-02-clerk-pro-plan]]"]
---

## Claim
Clerk is well-suited for paid consumer apps, prosumer tools, marketplaces, communities, and subscription products where retained users map to revenue. For free, ad-supported, or very low-ARPU consumer apps, alternatives like Supabase Auth or Firebase Auth may be cheaper, and the rule of thumb is justifying Clerk when retention maps to revenue.

## Why It Matters
Product teams can use retention-revenue alignment as the primary decision criterion for Clerk adoption, avoiding over- or under-investing in auth infrastructure based on app business model. The Q&A section explicitly states that for massive free audiences, the unit economics should be run first, as Clerk's per-MRU model may feel expensive once the free tier is outgrown.

## [FRICTION]
> [[2026-1104-clerk-compara-con-auth0-con-cifras-b2c-que-el-vault-mide-como-b2b]] (escrita hace semanas) compara cifras B2C de Auth0 ($35/$240) con Clerk, pero este nuevo átomo desde la fuente oficial de Clerk mismo enmarca la cuestión en términos de retención-revenue alignment en lugar de comparar cifras de competencia. Ambas pueden ser ciertas: el atom anterior foca en precios de competencia y este foca en criterios de producto. No hay contradicción directa sobre el uso de Clerk, pero el enfoque cambia de benchmarking competitivo a ajuste de producto.