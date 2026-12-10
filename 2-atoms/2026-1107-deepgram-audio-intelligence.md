---
id: 2026-1107-deepgram-audio-intelligence
type: atom
certainty: solid
sources: [sources/2026-11-07-deepgram-pricing.md]
links: ["[[2026-1107-deepgram-voice-agent]]", "[[2026-1107-deepgram-tts-pricing]]", "[[2026-1107-deepgram-stt-rates]]"]
---

## Claim
Deepgram Audio Intelligence features (Summarization, Topic Detection, Sentiment Analysis, Intent Recognition) are billed per 1,000 input and output tokens in addition to base transcription costs. They run on purpose-built small language models rather than general-purpose LLMs, which is why the per-unit cost is low: approximately $0.0003/1k input and $0.0006/1k output on Pay as you go, with 20% savings on Growth tier ($0.00024/1k in / $0.00048/1k out).

## Why It Matters
Audio Intelligence adds structured analysis on top of raw transcription at a relatively low marginal cost. The SLM-based architecture keeps per-token costs low compared to general-purpose LLM APIs, making it feasible to add sentiment, topics, and intent detection to voice workflows without dramatically increasing total cost. The 20% Growth discount applies to these features as well.

## [FRICTION]
> [[2026-1101-assemblyai-tarifas-por-hora-no-por-minuto]] (escrita hace ~4 semanas) afirma que AssemblyAI no publica descuentos por volumen públicamente en su FAQ, mientras que Deepgram publica sus tablas de descuento Growth con hasta 20% de ahorro y las mismas aplicaciones se extienden a las características de Audio Intelligence. La disponibilidad publica de descuentos no significa que los términos contractuales sean idénticos, pero la diferencia en transparencia sí es notable. Ambas afirmaciones pueden ser ciertas en sus contextos respectivos. Marcado para juicio humano, no auto-resuelto.