---
id: 2026-12-05-r2-data-catalog-iceberg
type: atom
certainty: tentative
sources: [sources/2026-12-05-cloudflare-r2.md]
links: ["[[2026-11-09-r2-sin-coste-de-egress]]", "[[2026-12-01-r2-migracion-progresiva]]"]
---

## Claim
R2 incluye un Data Catalog compatible con Iceberg que permite consultar datos estructurados almacenados en R2 desde almacenes SQL como DuckDB, Spark, Trino o Snowflake usando una sintaxis CREATE SECRET / ATTACH estándar.

## Why It Matters
Este capability transforma a R2 de mero almacenamiento de objetos a una capa de datos queryable, lo que permite a los equipos de IA y analytics ejecutar consultas directamente sobre logs y datasets sin tener que mover los datos a otro servicio, reduciendo la complejidad arquitectónica y los costos de transferencia.
