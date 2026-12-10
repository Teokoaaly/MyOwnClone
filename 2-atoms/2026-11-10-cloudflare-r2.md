---
id: 2026-11-10-cloudflare-r2
type: atom
certainty: tentative
sources: [sources/2026-11-10-cloudflare-r2.md]
links: ["[[2026-1022-costes-por-categoria-tenant]]", "[[2026-1023-hetzner-costes-por-categoria-vs-infraestructura-propia]]"]
---

## Claim
Cloudflare R2 es almacenamiento de objetos egress-free: se pueden almacenar y acceder a datos sin que la factura de egress se escale 1:1 con el crecimiento, a diferencia de los proveedores tradicionales como S3.

## Why It Matters
Muchas aplicaciones hoy en día esperan que los costos de egress crezcan linealmente con el volumen de datos, lo que crea un riesgo financiero cuando el tráfico explode. R2 elimina ese miedo al no cobrar por egress, lo que permite casos de uso como AI training data, logs y contenido de usuario donde el crecimiento de datos sería prohibitivo con S3. Además, al ser S3-compatible, los desarrolladores pueden migrar herramientas y SDKs sin reescribir el código.

## [FRICTION]
> [[2026-1022-costes-por-categoria-tenant]] estructura los costes en categorías facturables vs. absorbidos, pero no aborda el modelo de egress-free vs. egress-charged. Este átomo presiona esa frontera porque R2 introduce una variable distinta: no solo quién paga, sino que el egress no tenga costo alguno. Ambas pueden ser ciertas — R2 no cobra egress, pero el modelo de coste de miownclone aún no incluye una categoría para "egress-free" como diferenciador de proveedor. No auto-resuelto: juicio humano sobre si el diferenciador es de modelo de proveedor (R2) vs. de categoría de coste (miownclone).

## Verification
Capture date: 2026-11-10. Source word count: 2800. Status in sources: raw. URL: https://www.cloudflare.com/products/r2/