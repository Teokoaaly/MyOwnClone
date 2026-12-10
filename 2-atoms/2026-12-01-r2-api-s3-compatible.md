---
id: 2026-12-01-r2-api-s3-compatible
type: atom
certainty: solid
sources: [sources/2026-12-01-cloudflare-r2-pricing.md]
links: ["[[2026-1031-r2-api-compatible-s3-cambio-de-endpoint]]", "[[2026-11-30-r2-api-s3-compatible-mc]]"]
---

## Claim
R2 expone API compatible con S3, lo que permite usar herramientas, SDKs y pipelines existentes sin reescribir código de aplicación al cambiar de endpoint.

## Why It Matters
Esto reduce la fricción de migración a cero: teams can switch endpoints and continue using boto3, s3ctl u otros clientes sin cambios en el código, lo que hace viable un cambio de proveedor en producción.
