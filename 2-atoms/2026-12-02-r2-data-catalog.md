---
id: 2026-12-02-r2-data-catalog
type: atom
certainty: solid
sources: [sources/2026-12-02-cloudflare-products-r2.md]
links: ["[[2026-1101-r2-data-catalog-iceberg-consulta-sql]]", "[[2026-1129-www-cloudflare-com-developer-platform-products-r2]]"]
---

## Claim
R2 incluye un catálogo de datos Iceberg-compatible: se puede query logs y datos estructurados con SQL desde el almacén de datos favorito.

## Why It Matters
El catálogo Iceberg permite consultar los datos almacenados en R2 desde cualquier almacén SQL sin tener que mover los datos. Esto permite mejores decisiones de infraestructura al poder queries logs y datos estructurados directamente donde residen, habilitando análisis sin costos de transferencia.

## [FRICTION]
> La captura 2026-12-02-cloudflare-products-r2.md menciona que R2 ofrece "R2's Iceberg-compatible data catalog with your favorite SQL data warehouse to query logs and structured data formats." Esto es consistente con 2026-1101-r2-data-catalog-iceberg-consulta-sql.md que documenta el mismo caso de uso, confirmando que el catálogo Iceberg es una funcionalidad real y usable.
