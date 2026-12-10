---
id: 2026-11-29-assemblyai-prompting-realtime
type: atom
certainty: solid
sources: [sources/2026-11-29-assemblyai-pricing.md]
links: ["[[2026-11-29-assemblyai-stt-realtime]]", "[[2026-1101-assemblyai-addons-realtime-diarizacion-012-y-pii-012]]"]
---

## Claim
Los add-ons de Prompting del Realtime Speech-to-Text de AssemblyAI: **$0.05/hr en AssemblyAI-STT-3.7 New** y **"Not supported" en Universal-2**. Igual que en el modelo pre-recorded, prompting no está disponible para Universal-2 en el modo realtime.

## Why It Matters
A $0.05/hr sobre el modelo Realtime a $0.30/hr, Prompting representa un **+16,7 %** de incremento. El patrón "Not supported en Universal-2" se mantiene consistente entre los modelos pre-recorded y realtime, lo que refuerza que Universal-2 fue diseñado sin esta capa de personalización de prompts. Para clones que dependen de prompting para guiar la transcripción en tiempo real (por ejemplo, asistentes que responden a comandos específicos durante una llamada), los usuarios de Universal-2 quedan excluidos y deben considerar cambiar al modelo AssemblyAI-STT-3.7 New si prompting es crítico. Esto crea una segmentación del mercado: Universal-2 users tienen funcionalidades limitadas nativas, mientras que AssemblyAI-STT-3.7 New users pueden pagar $0.05/hr additional por prompting.

## [FRICTION]
> [[2026-1101-assemblyai-addons-realtime-diarizacion-012-y-pii-012]] (escrita hace ~8 semanas) afirma "Prompting $0.05/hr en AssemblyAI-STT-3.7 y \"Not supported\" en Universal-2" para el modelo realtime anterior. La captura del 11-29 mantiene exactamente la misma estructura: **$0.05/hr en AssemblyAI-STT-3.7-Realtime New vs "Not supported" en Universal-2**. Como el modelo anterior ya tenía "Not supported" en Universal-2 (antes llamado AssemblyAI-STT-3.7), no hay novedad en la compatibilidad — solo la confirmación persistente de que Universal-2 no soporta prompting independientemente del nombre del modelo. La fricción de nomenclatura persiste: usuarios que pasaron de AssemblyAI-STT-3.7 a AssemblyAI-STT-3.7-Realtime New pueden haber esperado cambios en la disponibilidad de features, pero la regla "Not supported en Universal-2" se mantiene invariante. Esto refuerza que la exclusión de Universal-2 de prompting es una decisión de diseño de modelo, no una consecuencia del nombre. Sin embargo, la captura actual introduce el sufijo "-New" en el modelo cobrante, lo que podría llevar a usuarios a preguntar si ahora sí hay prompting disponible para el modelo "nuevo" — la respuesta es no para Universal-2, sí para el modelo nuevo a $0.05/hr adicional. Marcado para juicio humano, no auto-resuelto.