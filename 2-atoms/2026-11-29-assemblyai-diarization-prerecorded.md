---
id: 2026-11-29-assemblyai-diarization-prerecorded
type: atom
certainty: solid
sources: [sources/2026-11-29-assemblyai-pricing.md, sources/2026-12-03-assemblyai-pricing.md]
links: ["[[2026-11-29-assemblyai-stt-base]]", "[[2026-1101-assemblyai-addons-prerecordado-diarizacion-keyterms-medical]]"]
---

## Claim
Los add-ons de Speaker Diarization del Pre-recorded Speech-to-Text de AssemblyAI cuestan **$0.02/hr en ambos modelos**: AssemblyAI-STT-3.7 New y Universal-2. Esto añade **+13,3 %** sobre Universal-2 ($0.15 → $0.17/hr) y **+9,5 %** sobre AssemblyAI-STT-3.7 New ($0.21 → $0.23/hr).

## Why It Matters
El caso de la diarización es el que más toca al vault: el flujo de entrevistas que describe [[2026-1022-separacion-de-hablantes-en-entrevistas]] necesita "saber quién es el hablante uno y quién eres tú" para que el retrieval no mezcle la voz del entrevistador con la del entrevistado — es exactamente Speaker Diarization. Su coste real es **$0.02/hr por encima del modelo**, o sea +13,3 % sobre Universal-2 ($0.15 → $0.17/hr) y +9,5 % sobre AssemblyAI-STT-3.7 New ($0.21 → $0.23/hr): una partida pequeña pero **no nula**, y que hay que facturar aparte si el producto ofrece la feature. El patrón de add-ons por hora también tiene un efecto de arquitectura de costes: cada feature activa multiplica la tarifa base, así que el precio "de entrada" que se comunica al cliente ($0.15/hr o $0.21/hr) nunca es el precio real de un pipeline con diarización + medical + keyterms. Medical Mode a $0.15/hr, con el mismo peso que el propio modelo Universal-2, es un aviso de que los add-ons pueden llegar a costar tanto como el modelo — y de que la decisión de qué feature se empaqueta y cuál se factura por separado es en sí misma una decisión de pricing del clon, no solo de consumo.

## [FRICTION]
> [[2026-1101-assemblyai-addons-prerecordado-diarizacion-keyterms-medical]] (escrita hace ~8 semanas) afirma exactamente lo mismo: "Speaker Diarization $0.02/hr (igual en Universal-3.5 Pro y en Universal-2)". La captura del 11-29 usa **AssemblyAI-STT-3.7 New** en lugar de Universal-3.5 Pro, pero el precio **$0.02/hr inmutable en ambos modelos** confirma que la diarización tiene el mismo coste independientemente del nombre del modelo flagship. No hay discrepancia de precio entre versiones — la fricción es únicamente de nomenclatura: Universal-3.5 Pro → AssemblyAI-STT-3.7 New. Dado que el precio se mantiene en $0.02/hr por encima de ambos, el átomo puede mantenerse consolidado sin necesidad de bifurcación por nombre de modelo. Sin embargo, si el vault rastrea proveedores por el nombre antiguo (Universal-3.5 Pro) vs el nuevo (AssemblyAI-STT-3.7 New), los usuarios podrían confundirse sobre si suscriben diarization para el modelo "viejo" o "nuevo". Marcado para juicio humano, no auto-resuelto.