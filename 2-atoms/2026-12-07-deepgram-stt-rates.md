---
id: 2026-12-07-deepgram-stt-rates
type: atom
certainty: solid
sources: [sources/2026-12-07-deepgram-pricing.md]
links: ["[[2026-12-07-deepgram-stt-addons]]", "[[2026-12-05-deepgram-stt-pricing]]"]
---

## Claim
Deepgram STT pricing varies by model (Flux, Nova-3) and type (monolingual, multilingual) and mode (streaming, pre-recorded). Flux STT English is $0.0077/min (streaming) / $0.0065/min (pre-recorded) on Pay as you go, and $0.0065/min (pre-recorded) on Growth. Nova-3 Monolingual is $0.0077/min (streaming) / $0.0065/min (pre-recorded) on Pay as you go. Nova-3 Multilingual is $0.0092/min (streaming) / $0.0078/min (pre-recorded) on Pay as you go. STT is billed per second with no block-based rounding; multichannel audio bills by total processed duration across channels.

## Why It Matters
The per-second billing granularity (no block rounding) favors applications with variable-duration audio, as a 14-second file bills exactly as 14 seconds. The model differentiation (Flux vs Nova-3, monolingual vs multilingual) allows cost optimization: Flux is ideal for English-only real-time voice agents, while Nova-3 Multilingual supports 60+ languages with speaker diarization and Smart Formatting for multilingual applications. The 20% Growth discount on per-unit rates makes the annual commitment cost-effective for predictable, sustained traffic, but the Pay as you go tier with no minimum is better for variable or prototypical usage. The per-second billing aligns with the add-on and Audio Intelligence per-token pricing, enabling straightforward total cost calculation.

## [FRICTION]
> [[2026-12-05-deepgram-stt-pricing]] (if exists) may contain different rate figures from an earlier capture period. The per-second billing detail and the specific rate figures (e.g., Flux STT English at $0.0077/min vs potential earlier captures at different rates) may have been adjusted. Both cannot reflect current rates simultaneously without one being based on stale information — marked for human judgment on rate reconciliation. The 20% Growth discount consistency across captures should be verified against the 12-05 atom's discount claims.
> [[2026-12-05-deepgram-stt-addons]] references STT add-on pricing (Redaction, Keyterm Prompting, Smart Formatting, Entity Detection, Speaker Diarization) billed per minute of audio. The STT rates atom addresses base transcription pricing, while the add-ons atom addresses optional features applied on top. The atoms address distinct cost layers (base STT vs add-ons) without contradiction, but the total cost of ownership must combine both sets of rates for accurate budgeting.