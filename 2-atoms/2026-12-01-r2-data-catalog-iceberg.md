---
id: 2026-12-01-r2-data-catalog-iceberg
type: atom
certainty: solid
sources: [sources/2026-12-01-cloudflare-r2-pricing.md]
links: ["[[2026-1106-r2-para-dataset-de-ia-y-modelos]]", "[[2026-10-29-r2-storage]]"]
---

## Claim
R2 incluye un Data Catalog compatible con Iceberg, lo que permite consultar datos estructurados almacenados en R2 desde motores de consulta SQL como DuckDB, Spark, Trino o Snowflake sin mover los datos.

## Why It Matters
Permite query-driven access a datasets en R2 desde el warehouse existente, lo que es útil para casos de AI/ML donde los pipelines de transformación y reporte operan sobre schemas conocidos sin necesidad de ETL previo ni copia de datos.
