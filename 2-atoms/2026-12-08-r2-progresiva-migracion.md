---
id: 2026-12-08-r2-progresiva-migracion
type: atom
certainty: solid
sources: [sources/2026-12-08-cloudflare-r2.md]
links: ["[[2026-12-01-r2-migracion-progresiva]]", "[[2026-12-06-r2-migracion-progresiva-y-datacatalog]]"]
---

## Claim
R2 permite migración progresiva: puede situarse frente a un proveedor de storage legacy y copiar objetos progresivamente a medida que son solicitados, tomando la complejidad fuera de la gestión de migración de datos.

## Why It Matters
R2 puede situarse en frente de su proveedor de storage legacy y copiar objetos progresivamente a medida que son solicitados, tomando la complejidad fuera de la gestión de migración de datos. Esto permite cambiar a R2 sin tener que gestionar una migración a gran escala de una sola vez, beneficiándose inmediatamente de los cero costos de egress.

## [FRICTION]
> La captura 2026-12-02-cloudflare-products-r2.md describe la misma capability de migración progresiva, confirmando que esta es una característica consistente y documentada del producto R2 a lo largo del tiempo.
---