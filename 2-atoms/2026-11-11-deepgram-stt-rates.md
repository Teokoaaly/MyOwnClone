---
id: 2026-11-11-deepgram-stt-rates
type: atom
certainty: solid
sources: [sources/2026-11-11-deepgram-pricing.md]
links: ["[[2026-11-11-deepgram-plan-comparison]]", "[[2026-11-11-deepgram-tts-pricing]]"]
--

## Claim

Deepgram STT pricing varies by model and plan: Nova-3 Monolingual is $0.0077/min (Pay as you go) / $0.0065/min (Growth), Nova-3 Multilingual is $0.0092/min / $0.0078/min, Flux STT English is $0.0077/min / $0.0065/min, and Flux STT Multilingual is $0.0078/min / $0.0068/min. STT is billed per second of processed audio with no block-based rounding; multichannel audio bills by total duration across all channels.

## Why It Matters

The per-second billing (vs per-minute rounding) reduces costs for short audio clips. Model selection (Flux vs Nova-3, monolingual vs multilingual) significantly impacts cost, and the Growth plan offers ~15% savings for predictable usage. The add-on features (Redaction, Keyterm Prompting, Entity Detection, Speaker Diarization) have separate per-minute rates that compound on top of base STT.

## [FRICTION]

> [[2026-11-10-deepgram-stt-rates]] (written yesterday) reports identical base rates for Nova-3 Monolingual and Flux STT English at $0.0077/min Pay as you go, but this 11-11 capture confirms the Growth plan rate for Flux STT English is $0.0065/min — matching Nova-3 Monolingual exactly. Both atoms can coexist: 11-10 captured the Pay as you go rate, while 11-11 reveals the Growth plan alignment. The overlap is complementary, not contradictory, but the coincidental rate match across different models warrants a note for human judgment, not auto-resolved.