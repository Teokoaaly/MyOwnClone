---
id: 2026-12-01-r2-workers-integracion
type: atom
certainty: solid
sources: [sources/2026-12-01-cloudflare-r2-pricing.md]
links: ["[[2026-1029-workers-ai]]", "[[2026-1107-r2-infraestructura-empresarial]]"]
---

## Claim
R2 está integrado nativamente con Cloudflare Workers, permitiendo acceder a buckets directamente desde código de Worker usando la API env.MY_BUCKET.put/env.MY_BUCKET.get sin necesidad de gestionar API keys ni SDKs externos.

## Why It Matters
Elimina la capa de infraestructura intermedia: los datos pueden leerse y escribirse desde Workers en tiempo real sin un servicio intermedio, reduciendo latencia y costos operativos para aplicaciones serverless que requieren almacenamiento.
