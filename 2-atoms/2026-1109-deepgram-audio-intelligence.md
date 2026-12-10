id: 2026-1109-deepgram-audio-intelligence
type: atom
certainty: solid
sources: [sources/2026-11-09-deepgram-com-pricing.md]
links: ["[[2026-1109-deepgram-precios-por-modelo]]", "[[2026-1107-deepgram-audio-intelligence]]"]
--

## Claim

Deepgram Audio Intelligence features (Summarization, Topic Detection, Sentiment Analysis, Intent Recognition) are billed per 1,000 input and output tokens on top of transcription costs, at $0.0003/1k in / $0.0006/1k out (Pay as you go) and $0.00024/1k in / $0.00048/1k out (Growth). These features run on purpose-built small language models rather than general-purpose LLMs, which explains the low per-unit cost. All Audio Intelligence features are available on the API and are plan-dependent (Growth availability noted as "-" in the table).

## Why It Matters

Audio Intelligence adds structured analysis on top of raw transcriptions, enabling applications to extract summaries, key topics, emotional tone, and user intent without building custom NLP pipelines. The token-based billing on top of transcription makes it cost-effective for moderate-volume use, but the per-unit cost scales with audio length and complexity. The plan-dependent availability (Growth shows "-" for all features) means that Audio Intelligence is effectively restricted to Pay as you go users or requires an Enterprise contract, creating a tiered feature-access problem for growing applications.

## [FRICTION]

> [[2026-1107-deepgram-audio-intelligence]] (escrita hace 2 días) confirma los rates de Audio Intelligence por token y su facturación sobre la transcripción, pero la captura del 11-07 y la del 11-09 muestran Growth availability como "-" en la tabla, lo que plantea la fricción de si las Audio Intelligence features están disponibles para Growth users bajo condiciones no documentadas en la tabla pública, o si el "-" significa realmente "no disponible" y requiere Enterprise. Ambas no pueden ser completamente correctas: o las features están disponibles para Growth con rates personalizados no mostrados en la tabla, o el "-" es un marcador de "no disponible para este plan" y los usuarios de Growth deben contactar a sales.

> La dependencia del plan crea una asimetría de acceso: los usuarios de Pay as you go pueden acceder a todas las features a rates publicados, mientras que los de Growth se quedan sin información clara sobre si pueden usarlas o no. Sin una segunda observación que aclare el acceso real de Growth, el vault no puede determinar si esto es un descuido de documentación o una restricción intencional del modelo de precios. Marcado para juicio humano, no auto-resuelto.