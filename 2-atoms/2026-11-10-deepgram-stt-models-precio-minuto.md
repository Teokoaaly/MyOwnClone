---
id: 2026-11-10-deepgram-stt-models-precio-minuto
type: atom
certainty: solid
sources: [sources/2026-11-10-deepgram-pricing.md]
links: ["[[2026-11-10-deepgram-stt-addons-minuto]]", "[[2026-11-10-deepgram-tts-precio-caracteres]]"]
---

## Claim

Los modelos de Speech-to-Text de Deepgram tienen tres tarifas por minuto en el plan Pay as you go: Flux STT English a $0.0077/min, Flux STT Multilingual a $0.0078/min, Nova-3 Monolingual a $0.0077/min y Nova-3 Multilingual a $0.0092/min. El plan Growth ofrece tarifas reducidas: Flux English a $0.0065/min, Flux Multilingual a $0.0068/min, Nova Monolingual a $0.0065/min y Nova Multilingual a $0.0078/min. La facturación es por segundo de audio procesado sin redondeo a bloques.

## Why It Matters

Esta tabla de cuatro modelos (Flux/Nova × monolingüe/multilingüe) cubre los casos de uso principales: Flux para voz agente en tiempo real y Nova para transcriptión por lotes multilingüe. Las diferencias de precio entre monolingüe y multilingüe son modestos para Flux (1%) pero más notables para Nova (20%). Para proyectos multilingües en streaming, el modelo multilingüe de Nova permite soportar "múltiples idiomas en tiempo real" según la documentación del producto, mientras que Flux STT está optimizado para casos de uso de voz agente donde la latencia y el costo importan más.

---