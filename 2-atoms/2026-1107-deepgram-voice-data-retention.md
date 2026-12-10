---
id: 2026-1107-deepgram-voice-data-retention
type: atom
certainty: solid
sources: [sources/2026-11-07-deepgram-pricing.md]
links: ["[[2026-1107-deepgram-compliance]]", "[[2026-1107-deepgram-faq-concurrency-overe]]"]
---

## Claim
Deepgram's voice data retention policy states that the company logs what it retains and explicitly that customers' audio is never used for training or improving their models. The policy distinguishes between what Deepgram retains for operational purposes and what customer audio is never used for, creating a privacy boundary around source audio data.

## Why It Matters
For applications dealing with sensitive voice data, the guarantee that customer audio isn't used for model training is a key privacy feature. This distinguishes Deepgram from some competitors who may use customer data to improve models, and it aligns with privacy expectations under GDPR and other regulations. The policy's specifics about what IS logged vs what is never used should be explicitly reviewed for each use case.

## [FRICTION]
> [[2026-1101-assemblyai-tarifas-por-hora-no-por-minuto]] (escrita hace ~4 semanas) afirma que los términos de retención y uso de datos de AssemblyAI no están tan claramente documentados en la FAQ pública, mientras que Deepgram explicitly states what it logs, what it retains, and that customer audio is never used for model training. La diferencia en claridad contractual no hace que uno sea "incorrecto" y el otro "correcto", pero sí crea diferentes niveles de confianza y visibilidad para los evaluadores que requieren garantías de privacidad explícitas. Ambas afirmaciones pueden ser ciertas en la medida en que cada compañía divulga públicamente. Marcado para juicio humano, no auto-resuelto.