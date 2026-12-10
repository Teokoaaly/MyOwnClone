---
id: 2026-12-05-r2-workers-api
type: atom
certainty: tentative
sources: [sources/2026-12-05-cloudflare-r2.md]
links: ["[[2026-11-30-r2-api-s3-compatible-mc]]", "[[2026-12-05-r2-data-catalog-iceberg]]"]
---

## Claim
R2 expone una API nativa de Cloudflare Workers para operaciones de put y get directamente sobre buckets, usando `env.MY_BUCKET.put(key, body)` y `env.MY_BUCKET.get(key)`, eliminando la necesidad de SDKs externos o keys API en código de Workers.

## Why It Matters
Este modelo de integración nativa reduce la latencia y la complejidad operativa al permitir que el código de Workers acceda al almacenamiento con la misma latencia que las otras primitivas de la plataforma, facilitando arquitecturas sin servidor que lean y escriban datos como primera clase.
