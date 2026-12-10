---
id: 2026-12-04-deepgram-stt-pricing
type: atom
certainty: solid
sources: [sources/2026-12-04-deepgram-pricing.md]
links: ["[[2026-12-04-deepgram-pay-as-you-go]]", "[[2026-12-04-deepgram-tts-pricing]]"]
---

## Claim

Deepgram Nova-3 Monolingual STT costs $0.0048/min and Flux STT English costs $0.0065/min (promo); billing is per second with no block-based rounding; multichannel audio bills by total processed duration across channels.

## Why It Matters

Per-second billing benefits projects with irregular audio lengths, and the multichannel model (stereo files bill as total duration) is favorable for users processing stereo or multi-track audio without per-channel rounding.

## [FRICTION]

> [[2026-12-04-deepgram-tts-pricing]] lists TTS pricing that may be preferable for some use cases. Both can be true: a project may use STT for transcription and TTS for synthesis, or choose one over the other depending on cost. No silent overwrite — marked for human judgment on modality selection.