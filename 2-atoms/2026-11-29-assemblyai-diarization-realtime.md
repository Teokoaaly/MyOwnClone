---
id: 2026-11-29-assemblyai-diarization-realtime
type: atom
certainty: solid
sources: [sources/2026-11-29-assemblyai-pricing.md]
links: ["[[2026-11-29-assemblyai-stt-realtime]]", "[[2026-1101-assemblyai-addons-realtime-diarizacion-012-y-pii-012]]"]
---

## Claim
Los add-ons de Speaker Diarization del Realtime Speech-to-Text de AssemblyAI cuestan **$0.02/hr en ambos modelos**: AssemblyAI-STT-3.7 New y Universal-2. Igual que en el modelo pre-recorded, $0.02/hr sobre $0.30/hr (realtime) representa +6,7 %, y sobre $0.15/hr (Universal-2 pre-recorded) representa +13,3 %.

## Why It Matters
Speaker Diarization a $0.02/hr en tiempo real mantiene el mismo patrón de precios que el modelo pre-recorded: $0.02/hr inmutable independientemente del modelo. A $0.30/hr (realtime AssemblyAI-STT-3.7 New), diarization lleva el costo total a $0.32/hr (+6,7 %). A $0.15/hr (Universal-2 pre-recorded), lleva el costo a $0.17/hr (+13,3 %). Para aplicaciones de entrevistas en tiempo real, esto es crítico: saber quién habla cuando es esencial para el retrieval y el análisis, y el costo adicional de $0.02/hr es pequeño comparado con el valor de tener transcripciones desglosadas por hablante. El patrón consistente entre pre-recorded y realtime ($0.02/hr en ambos) sugiere que diarization es un costo operativo base de la pipeline de transcripción, no una feature premium diferenciadora.

## [FRICTION]
> [[2026-1101-assemblyai-addons-realtime-diarizacion-012-y-pii-012]] (escrita hace ~8 semanas) afirma "Speaker Diarization $0.02/hr en ambos" para el modelo realtime anterior. La captura del 11-29 mantiene exactamente el mismo precio $0.02/hr en AssemblyAI-STT-3.7-Realtime New y Universal-2, confirmando que el precio de diarization se ha mantenido invariante a través de las actualizaciones de modelo y la reestructuración de pricing de tiempo real (de $0.45/hr a $0.30/hr para el modelo nuevo). La estabilidad de $0.02/hr en cuatro capturas diferentes (pre-recorded y realtime, en dos versiones de modelo) fortalece la afirmación de que este es un costo operativo fijo de AssemblyAI, no una feature con precios volátiles. La fricción residual es solo de nomenclatura: usuarios que tracking por el nombre antiguo (AssemblyAI-STT-3.7) pueden no darse cuenta de que el precio de $0.02/hr también se aplica al nuevo nombre (AssemblyAI-STT-3.7-Realtime New), ya que la captura actual reestructura todo el catálogo bajo el sufijo "-New". Marcado para juicio humano, no auto-resuelto.