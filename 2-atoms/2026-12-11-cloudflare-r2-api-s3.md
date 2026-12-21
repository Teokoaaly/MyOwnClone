---
id: 2026-12-11-cloudflare-r2-api-s3
type: atom
certainty: tentative
sources: [sources/2026-12-11-cloudflare-products-r2.md]
links: ["[[2026-12-11-cloudflare-r2-sin-egress]]", "[[2026-12-11-cloudflare-r2-migracion-progresiva]]"]
---

## Claim
R2 expone API compatibles con S3: se pueden usar herramientas y SDKs existentes sin reescribir código, lo que hace la migración un reemplazo drop-in.

## Why It Matters
Los equipos pueden migrar a R2 manteniendo sus flujos de trabajo, scripts y herramientas actuales de S3, eliminando la necesidad de capacitación nueva o reingeniería de código, lo que reduce drásticamente el tiempo y riesgo de adopción.

## [FRICTION]
Ningún conflicto identificado. La API S3-compatible es un habilitador técnico para la migración progresiva y la eliminación de vendor lock-in.