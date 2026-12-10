---
id: 2026-11-29-deepgram-stt-rates
type: atom
certainty: solid
sources: [sources/2026-11-29-deepgram-pricing.md]
links: ["[[2026-11-29-deepgram-plan-comparison]]", "[[2026-11-29-deepgram-tts-pricing]]"]
---

## Claim

Deepgram STT pricing varies by model and plan: Nova-3 Monolingual is $0.0048/min (Pay as you go) / $0.0042/min (Growth), Nova-3 Multilingual is $0.0058/min (Pay as you go) / $0.0050/min (Growth), Flux STT English is $0.0065/min (Pay as you go) / $0.0058/min (Growth), and Flux STT Multilingual is $0.0078/min (Pay as you go) / $0.0070/min (Growth). STT is billed per second of processed audio with no block-based rounding; multichannel audio bills by total duration across all channels.

## Why It Matters

The per-second billing (vs per-minute rounding) reduces costs for short audio clips. Model selection (Flux vs Nova-3, monolingual vs multilingual) significantly impacts cost, and the Growth plan offers ~15-19% savings for predictable usage. The add-on features (Redaction, Keyterm Prompting, Entity Detection, Speaker Diarization) have separate per-minute rates that compound on top of base STT. Existing deployments of Nova-2, Enhanced, and Base models remain at unchanged rates.

## [FRICTION]

> [[2026-11-11-deepgram-stt-rates]] (written yesterday) reports Nova-3 Monolingual at $0.0077/min (Pay as you go) / $0.0065/min (Growth) and Flux STT English at $0.0077/min / $0.0065/min. This 11-29 capture shows significantly lower rates: Nova-3 Monolingual at $0.0048/min / $0.0042/min and Flux STT English at $0.0065/min / $0.0058/min. The rate reductions appear to be promotional or version-based (Nova-3 vs Nova-2). Both atoms can coexist: 11-11 captures the Nova-2/Enhanced/Base legacy rates for existing deployments, while 11-29 captures the current Nova-3 pricing. The overlap is complementary regarding legacy vs current pricing, but the substantial rate drop for equivalent model tiers warrants a note for human judgment, not auto-resolved.
