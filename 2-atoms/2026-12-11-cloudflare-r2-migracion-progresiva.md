---
id: 2026-12-11-cloudflare-r2-migracion-progresiva
type: atom
certainty: tentative
sources: [sources/2026-12-11-cloudflare-products-r2.md]
links: ["[[2026-12-11-cloudflare-r2-api-s3]]", "[[2026-12-11-cloudflare-r2-block-vendedor]]"]
---

## Claim
R2 permite migración progresiva: puede sentarse delante de un proveedor de storage legacy y copiar objetos progresivamente a petición, complejizando la gestión de la migración de datos.

## Why It Matters
Las organizaciones pueden cambiar a R2 sin tener que gestionar una migración a gran escala de una sola vez. Al configurar R2 para que saque objetos del proveedor legacy bajo demanda, la complejidad de la migración se distribuye en el tiempo, reduciendo el riesgo y permitiendo beneficiarse de cero egresos inmediatamente.

## [FRICTION]
Ningún conflicto identificado. Esta afirmación trabaja en conjunto con la API S3-compatible para permitir rutas de migración gradual sin interrupciones.