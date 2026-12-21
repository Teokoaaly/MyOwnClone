---
id: 2026-12-11-cloudflare-r2-api-workers
type: atom
certainty: tentative
sources: [sources/2026-12-11-cloudflare-products-r2.md]
links: ["[[2026-12-11-cloudflare-r2-data-catalog]]", "[[2026-12-11-cloudflare-r2-block-vendedor]]"]
---

## Claim
R2 expone una API nativa de Cloudflare Workers para operaciones de put y get directamente sobre buckets, usando `env.MY_BUCKET.put(key, body)` y `env.MY_BUCKET.get(key)`, eliminando la necesidad de SDKs externos o keys API en código de Workers.

## Why It Matters
Este modelo de integración nativa reduce la latencia y la complejidad operativa al permitir que el código de Workers acceda al almacenamiento con la misma latencia que otras primitivas de la plataforma, facilitando arquitecturas sin servidor que lean y escriban datos como primera clase sin capas de abstracción adicionales.

## [FRICTION]
Ningún conflicto identificado. La API nativa de Workers es un diferenciador clave que, combinado con el Data Catalog Iceberg, habilita pipelines de IA completos dentro de la plataforma Cloudflare sin necesidad de infraestructura de storage externa.