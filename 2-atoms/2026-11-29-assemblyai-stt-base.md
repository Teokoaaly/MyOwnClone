---
id: 2026-11-29-assemblyai-stt-base
type: atom
certainty: solid
sources: [sources/2026-11-29-assemblyai-pricing.md]
links: ["[[2026-1031-assemblyai-pricing]]", "[[2026-1101-assemblyai-tarifas-por-hora-no-por-minuto]]"]
---

## Claim
El precio base del Pre-recorded Speech-to-Text de AssemblyAI se publica **por hora de audio, no por minuto**: **AssemblyAI-STT-3.7 New a $0.21/hr** ("The most accurate async speech-to-text model… works across 18 languages, with native code switching and our most accurate speaker diarization yet") y **Universal-2 a $0.15/hr** ("trained on over 12.5 million hours of audio data. Supports 99 languages"). Ambos con la misma estructura: columna "Pay as you go" con la tarifa y columna "Custom" que solo dice "Contact sales".

## Why It Matters
Esto fija la **unidad de medida** con la que hay que cotizar un módulo de voz en el vault: la hora, no el minuto. Con Universal-2 a $0.15/hr, un tenant que consume 10 horas de audio al mes cuesta **$1,50**; 100 tenants con 5 horas cada uno cuestan **$75/mes** en transcripción. Frente al techo de hosting de ≤ €4/mes documentado en [[2026-1023-hetzner-presupuesto-4-euros-no-alcanza]], la partida de audio **no es una línea marginal del presupuesto de infraestructura**: se vuelve material en cuanto el producto tiene usuarios reales. Y el tipo de línea que genera es de consumo variable por tenant — encaja en la categoría `categoryCloneResponses` que [[2026-1022-costes-por-categoria-tenant]] define como facturable al cliente, no en `categoryPlatformOps`. El coste dominante sigue siendo el SaaS por asiento, no la transcripción: la fricción real está en elegir proveedor, y el átomo hermano [[2026-1031-deepgram-pricing]] ya plantea esa comparación per-minute vs per-seat.

## [FRICTION]
> [[2026-1101-assemblyai-tarifas-por-hora-no-por-minuto]] (escrita hace ~8 semanas) afirma que "El precio base del Pre-recorded Speech-to-Text de AssemblyAI se publica **por hora de audio, no por minuto**: Universal-3.5 Pro a **$0.21/hr** y Universal-2 a **$0.15/hr**". La captura del 11-29 renombra el modelo flagship a **AssemblyAI-STT-3.7 New** manteniendo el mismo precio $0.21/hr, lo que sugiere un rebranding más que un cambio de precio. Ambas pueden ser correctas simultáneamente si el nombre cambió pero la tarifa se mantuvo: no hay fricción de precio, solo de nomenclatura. Marcado para juicio humano, no auto-resuelto.