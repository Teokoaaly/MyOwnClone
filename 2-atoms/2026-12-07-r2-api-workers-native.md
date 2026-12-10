---
id: 2026-12-07-r2-api-workers-native
type: atom
certainty: solid
sources: [sources/2026-12-07-cloudflare-r2.md]
links: ["[[2026-11-09-r2-api-workers-native]]", "[[2026-12-05-r2-workers-api]]"]
---

## Claim
Accede a los buckets de R2 directamente desde el código de Workers sin tener que gestionar API keys y SDKs mediante una API nativa de Workers.

## Why It Matters
La API nativa de Workers permite un acoplamiento estrecho entre compute y storage en la plataforma global de Cloudflare, eliminando la sobrecarga de credenciales y simplificando el patrón de acceso a datos en edge. Esto reduce la latencia y los costos operativos al mantener la lectura/escritura de datos dentro de la red de Cloudflare.

## [FRICTION]
> [[2026-11-09-r2-api-workers-native]] afirma la misma capability de API nativa de Workers. La captura del 2026-12-07 re-observa esta feature, lo que sugiere estabilidad en la oferta de la API y no es un cambio temporal. Ambas afirmaciones son compatibles: el vault cuenta con documentación consistente sobre la API nativa desde captures consecutivas, confirmando que R2 mantiene esta capability a lo largo del tiempo.

---