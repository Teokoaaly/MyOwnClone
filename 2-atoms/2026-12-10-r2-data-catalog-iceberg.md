---
id: 2026-12-10-r2-data-catalog-iceberg
type: atom
certainty: solid
sources: [sources/2026-12-10-cloudflare-r2.md]
links: ["[[2026-12-01-r2-data-catalog-iceberg]]", "[[2026-12-08-r2-datacatalog]]"]
---

## Claim
R2 incluye un Data Catalog compatible con Iceberg que permite esquemas estructurados y consultas SQL usando motores favoritos (DuckDB, Spark, Trino, Snowflake) para acceder a logs y datos estructurados almacenados en R2.

## Why It Matters
El Data Catalog elimina la necesidad de mover datos a un warehouse separado para análisis. Los equipos pueden query logs y datasets directamente donde residen, usando herramientas familiares, lo que reduce la complejidad de ETL y los costos de transferencia de datos entre servicios.

## [FRICTION]
> Ninguna fricción detectada: el catálogo Iceberg está documentado consistente desde noviembre 2026 y compatible con motores SQL estándar, sin contradicciones con átomos previos.