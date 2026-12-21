---
id: 2026-12-13-cloudflare-r2-workers-native
type: atom
certainty: solid
sources: [0-raw/2026-12-13-cloudflare-r2.md]
links: ["[[2026-12-07-r2-api-workers-native]]", "[[2026-11-09-r2-api-workers-native]]"]
---

## Claim
R2 se puede acceder directamente desde Cloudflare Workers code usando la API nativa, sin tener que gestionar API keys y SDKs externos.

## Why It Matters
Acceder a los buckets de R2 directamente desde Workers code elimina la complejidad de tener que juggle API keys y SDKs. El native Workers API permite put y get operations directamente en el env object, haciendo el código más simple y el acceso más eficiente. Esto es especialmente relevante para aplicaciones serverless que necesitan almacenamiento de objetos sin la sobrecarga de configuración externa.

## [FRICTION]
> [[2026-12-07-r2-api-workers-native]] afirma la misma capability de API nativa de Workers. La captura del 2026-12-13 re-observa esta feature, lo que refuerza que R2 mantiene su posición como opción favorable para cargas de trabajo que necesitan acceso directo desde Workers. Ambas afirmaciones son compatibles y se refuerzan mutuamente: la consistencia en el tiempo sugiere que esta no es una promoción temporal sino una capability estable de R2.