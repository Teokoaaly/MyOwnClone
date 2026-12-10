---
id: 2026-12-02-r2-workers-api
type: atom
certainty: solid
sources: [sources/2026-12-02-cloudflare-products-r2.md]
links: ["[[2026-1102-r2-binding-nativo-en-workers]]", "[[2026-1110-cloudflare-r2]]"]
---

## Claim
R2 permite acceso nativo desde Workers: se pueden acceder a los buckets directamente desde el código de Workers sin tener que manejar API keys ni SDKs.

## Why It Matters
Esta integración nativa elimina la complejidad de gestionar credenciales y SDKs separados. Los desarrolladores pueden leer y escribir en R2 buckets usando el Workers API de forma directa, reduciendo la superficie de ataque y simplificando el código de aplicación.

## [FRICTION]
> La captura 2026-12-02-cloudflare-products-r2.md afirma que R2 brinda "Part of Cloudflare Workers: Access your R2 buckets directly from your Workers code without having to juggle API keys and SDKs." Esto es consistente con 2026-1102-r2-binding-nativo-en-workers.md que documenta el mismo patrón de integración nativa, validando que Workers puede acceder a R2 sin credenciales externas.
