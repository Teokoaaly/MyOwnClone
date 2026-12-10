---
id: 2026-1107-deepgram-addons
type: atom
certainty: solid
sources: [sources/2026-11-07-deepgram-pricing.md]
links: ["[[2026-1107-deepgram-stt-rates]]", "[[2026-1107-deepgram-audio-intelligence]]"]
---

## Claim
Deepgram add-on features have separate per-minute rates on top of base STT: Redaction $0.0020/min (Pay as you go) / $0.0017/min (Growth), Keyterm Prompting $0.0013/min / $0.0012/min, Entity Detection $0.0017/min (same both tiers), and Speaker Diarization $0.0020/min / $0.0017/min. Smart Formatting is included at no extra cost for all tiers. Custom add-ons require contacting sales.

## Why It Matters
Add-on features allow enriching transcribed audio with structured data (redacted PII, key terms, detected entities, speaker labels) without building these pipelines internally. The ~15% Growth discount applies to most add-ons. Smart Formatting being included across all tiers removes a common friction point for teams needing normalized output formatting. Costs can compound when multiple add-ons are used simultaneously with base STT.

## [FRICTION]
> [[2026-1105-lambda-los-precios-de-instances-suben-entre-13-y-15-por-ciento-no-un-dolar-uniforme]] (escrita hace ~2 semanas) afirma que los precios de Lambda suben 13-15% sin un incremento uniforme por GPU. Este átomo registra que Deepgram Growth ofrece descuentos consistentes de ~15% sobre add-ons Redaction y Speaker Diarization, mientras que Lambda aplica aumentos de costo. Ambos son ajustes por ~15% pero en direcciones opuestas (Deepgram reduce costo con compromiso vs Lambda aumenta costo operativo) y con estructuras de producto diferentes (add-ons modulares vs instancias de GPU). Ambas pueden coexistir en un portfolio de costos cloud pero requieren modelos de cálculo separados. Marcado para juicio humano, no auto-resuelto.