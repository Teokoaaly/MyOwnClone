---
id: 2026-12-11-cloudflare-r2-data-catalog
type: atom
certainty: tentative
sources: [sources/2026-12-11-cloudflare-products-r2.md]
links: ["[[2026-12-11-cloudflare-r2-sin-egress]]", "[[2026-12-11-cloudflare-r2-api-workers]]"]
---

## Claim
R2 incluye un Data Catalog compatible con Iceberg: permite consultar datos estructurados almacenados en R2 desde almacenes SQL como DuckDB, Spark, Trino o Snowflake usando sintaxis CREATE SECRET / ATTACH estándar.

## Why It Matters
Transforma a R2 de mero storage de objetos a una capa de datos queryable, permitiendo a equipos de IA y analytics ejecutar consultas directamente sobre logs y datasets sin tener que mover los datos a otro servicio, reduciendo la complejidad arquitectónica y los costos de transferencia.

## [FRICTION]
Ningún conflicto identificado. El Data Catalog Iceberg es un complemento de valor que trabaja junto con la API nativa de Workers para habilitar arquitecturas sin servidor sobre datos almacenados en R2.