---
id: 2026-12-10-r2-workers-integracion
type: atom
certainty: solid
sources: [sources/2026-12-10-cloudflare-r2.md]
links: ["[[2026-12-01-r2-workers-integracion]]", "[[2026-12-07-r2-api-workers-native]]"]
---

## Claim
R2 forma parte nativa de Cloudflare Workers: los desarrolladores pueden acceder a los buckets directamente desde el código de Workers sin necesidad de manejar API keys ni SDKs externos, usando el env bucket nativo.

## Why It Matters
La integración nativa elimina la capa de infraestructura adicional y la latencia de llamadas API externas. Los Workers pueden leer y escribir en R2 con operaciones de bajo nivel, lo que habilita casos de uso como respuestas en tiempo real, processing de eventos y aplicaciones serverless que requieren acceso directo a almacenamiento de objetos.

## [FRICTION]
> Ninguna fricción detectada: la API nativa de Workers para R2 está documentada consistentemente desde noviembre 2026 y no entra en conflicto con átomos existentes sobre SDKs externos o modelos de credenciales alternativos.