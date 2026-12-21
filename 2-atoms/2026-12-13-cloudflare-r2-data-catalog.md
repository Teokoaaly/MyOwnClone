---
id: 2026-12-13-cloudflare-r2-data-catalog
type: atom
certainty: tentative
sources: [0-raw/2026-12-13-cloudflare-r2.md]
links: ["[[2026-1031-r2-egress-cero-contrasta-con-egress-de-workers]]", "[[2026-11-30-r2-api-s3-compatible-mc]]"]
---

## Claim
R2 tiene un catálogo de datos compatible con Iceberg que permite consultar logs y datos estructurados almacenados en R2 desde cualquier motor SQL favorito.

## Why It Matters
Usar el catálogo de datos Iceberg-compatible de R2 con tu data warehouse favorito (DuckDB, Spark, Trino o Snowflake) permite consultar datos estructurados almacenados en R2 sin tener que mover los datos. Esto habilita casos de uso analíticos directamente sobre los datos en R2, aprovechando las querys SQL familiares sin costo de transferencia de datos hacia el warehouse.

## [FRICTION]
> [[2026-1031-r2-egress-cero-contrasta-con-egress-de-workers]] documenta el caso de uso de Data Catalog, y esta nota extiende esa creencia añadiendo la capacidad Iceberg. La captura del 2026-12-13 confirma que R2 anuncia un Data Catalog Iceberg-compatible, pero el funcionamiento real y la compatibilidad con diferentes engines SQL puede variar. Ambas pueden ser ciertas: el anuncio de Iceberg-compatible Data Catalog es real, pero los detalles de implementación y compatibilidad con engines específicos requerirían validación práctica. Esta nota está marcada para juicio humano, no auto-resuelto, ya que la funcionalidad anunciada existe pero su implementación práctica necesita验证.