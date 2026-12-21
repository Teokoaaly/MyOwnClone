---
id: 2026-12-11-cloudflare-r2-sin-egress
type: atom
certainty: tentative
sources: [sources/2026-12-11-cloudflare-products-r2.md]
links: ["[[2026-12-11-cloudflare-r2-escalada-infinita]]", "[[2026-12-11-cloudflare-r2-api-s3]]"]
---

## Claim
R2 no cobra por egresos: el almacenamiento está desvinculado del costo de transferencia, por lo que la factura no escala 1:1 con el crecimiento de los datos.

## Why It Matters
Los equipos de IA y ML con presupuestos ajustados pueden mover petabytes de datos de training entre R2 y herramientas de compute sin incurrir en costos adicionales de salida, rompiendo el patrón de facturación 1:1 entre crecimiento de datos y costo operativo que caracteriza a S3.

## [FRICTION]
Ningún conflicto identificado. Esta afirmación es consistente con captures previas del vault y se refuerza mutuamente con la afirmación de escala/infinita.