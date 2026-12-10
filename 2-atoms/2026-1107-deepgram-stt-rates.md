---
id: 2026-1107-deepgram-stt-rates
type: atom
certainty: solid
sources: [sources/2026-11-07-deepgram-pricing.md]
links: ["[[2026-1107-deepgram-free-credit]]", "[[2026-1107-deepgram-growth-plan]]", "[[2026-1107-deepgram-tts-pricing]]", "[[2026-1107-deepgram-audio-intelligence]]"]
---

## Claim
Deepgram STT pricing varies by model and plan: Nova-3 Monolingual is $0.0077/min (Pay as you go) / $0.0065/min (Growth), Nova-3 Multilingual is $0.0092/min / $0.0078/min, Flux STT English is $0.0077/min / $0.0065/min, and Flux STT Multilingual is $0.0078/min / $0.0068/min. STT is billed per second of processed audio with no block-based rounding; multichannel audio bills by total duration across all channels.

## Why It Matters
The per-second billing (vs per-minute rounding) reduces costs for short audio clips. Model selection (Flux vs Nova-3, monolingual vs multilingual) significantly impacts cost, and the Growth plan offers ~15% savings for predictable usage. The add-on features (Redaction, Keyterm Prompting, Entity Detection, Speaker Diarization) have separate per-minute rates that compound on top of base STT.

## [FRICTION]
> [[2026-1105-lambda-los-precios-de-instances-suben-entre-13-y-15-por-ciento-no-un-dolar-uniforme]] (escrita hace ~2 semanas) afirma que los precios de Lambda suben entre 13-15% sin un incremento uniforme. Este átomo registra que Deepgram Growth ofrece un descuento fijo de ~15% sobre las tarifas Pay as you go, mientras que Lambda aplica aumentos de costo sobre tarifas base — ambos son ajustes porcentuales pero en direcciones opuestas (reducción vs aumento) y con mecanismos de cálculo distintos. Ambas pueden coexistir pero sirven propósitos diferentes: Deepgram descuento por compromiso vs Lambda aumento de costo operativo. Marcado para juicio humano, no auto-resuelto.