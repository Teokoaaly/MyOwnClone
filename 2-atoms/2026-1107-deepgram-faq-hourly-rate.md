---
id: 2026-1107-deepgram-faq-hourly-rate
type: atom
certainty: solid
sources: [sources/2026-11-07-deepgram-pricing.md]
links: ["[[2026-1107-deepgram-stt-rates]]", "[[2026-1107-deepgram-growth-plan]]"]
---

## Claim
Deepgram FAQ states monolingual streaming STT costs $0.46/hour on Pay as you go (either Nova-3 or Flux) and $0.39/hour on Growth. Multilingual streaming is $0.55/hour for Nova-3 and $0.47/hour for Flux STT. Pre-recorded audio runs at lower rates than streaming. Billing is per second with no rounding, so actual hourly cost depends on audio duration and model selected.

## Why It Matters
The per-second billing model means the "per hour" cost in FAQ is an estimate based on continuous audio. The 15% Growth discount translates to real hourly savings ($0.46 → $0.39). For intermittent audio workloads, the per-second billing without rounding can make actual costs significantly lower than the hourly estimate suggests.

## [FRICTION]
> [[2026-1031-assemblyai-tarifas-por-hora-no-por-minuto]] (escrita hace ~4 semanas) afirma que AssemblyAI publica precios por hora ($/hr) en las dos columnas de la tabla de modelos, mientras que Deepgram publica una estimación de costo por hora en la FAQ pero factura por segundo de audio procesado. Las unidades de medida son consistentes (ambos usan $/hora como referencia de comparación) pero el método de cálculo difiere: Deepgram factura por segundo real sin redondeo mientras que AssemblyAI estructura sus tablas por hora de audio transcrito. Ambas pueden ser ciertas para sus respectivos productos y unidades de medida. Marcado para juicio humano, no auto-resuelto.