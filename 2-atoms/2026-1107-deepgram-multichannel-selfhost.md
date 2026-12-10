---
id: 2026-1107-deepgram-multichannel-selfhost
type: atom
certainty: solid
sources: [sources/2026-11-07-deepgram-pricing.md]
links: ["[[2026-1107-deepgram-stt-rates]]", "[[2026-1107-deepgram-compliance]]"]
---

## Claim
Deepgram bills multichannel audio by total processed duration across all channels (e.g., a 10-minute stereo file bills as 20 minutes). Self-hosted or private cloud deployment is available on Enterprise tier only, requiring NVIDIA GPUs in the user's own VPC or on-prem hardware, for teams with data sovereignty or security requirements that rule out cloud processing.

## Why It Matters
Multichannel billing means stereo audio effectively doubles the cost compared to mono, which is important for cost modeling in multi-microphone setups. The Enterprise-only self-host option creates a clear tier boundary: teams needing data sovereignty must commit to the $4K+/year minimum Growth plan or custom Enterprise pricing, with additional GPU infrastructure costs on top.

## [FRICTION]
> [[2026-1103-workos-captura-cruda-no-trae-tabla-de-soporte]] (escrita hace ~3 semanas) afirma que la captura cruda de WorkOS no incluye tabla de soporte ni sección Enterprise, mientras que Deepgram exponen claramente laslimitaciones de multichannel billing y las opciones de self-hosting en la misma página de precios. La diferencia en transparencia — Deepgram detalla ambos aspectos en la página pública vs WorkOS que los oculta o estructura de manera diferente — no hace que uno sea "correcto" y el otro "incorrecto", pero sí crea diferentes niveles de informacion previa para los evaluadores. Marcado para juicio humano, no auto-resuelto.