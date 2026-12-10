---
id: 2026-11-11-assemblyai-pricing-sync-api
type: atom
certainty: solid
sources: [sources/2026-11-11-assemblyai-pricing.md]
links: ["[[2026-11-11-assemblyai-pricing-dictation-api]]", "[[2026-11-11-assemblyai-pricing-tts-15-por-million-caracteres]]"]
---

## Claim

Sync Speech-to-Text API delivers finished transcripts in a single API call at $0.30/hr, processing up to 20 minutes per request with ~134ms (p50) latency, including per-word timing and confidence across 18 languages – billed per hour of audio processed.

## Why It Matters

The single-call, no-polling model at $0.30/hr eliminates the operational complexity of job management and WebSocket maintenance, making it ideal for short-duration transcription needs (under 20 minutes) where immediate results are required – the per-word timing and confidence data also enables downstream processing for quality assessment or automated formatting without additional API calls.

## [FRICTION]

> [[2026-11-10-assemblyai-pricing-sync-api]] (written yesterday) does not yet exist as a standalone atom, but the 11-11 capture confirms the Sync API at $0.30/hr – this rate is identical to the Pre-recorded Universal-3.5 Pro rate ($0.30/hr? wait, that's $0.21/hr) and the Dictation API ($0.62/hr), creating a three-way pricing relationship where users must distinguish whether per-hour billing applies per audio hour or per processed request hour, and the 20-minute per-request limit may require multiple calls for longer audio, potentially making the effective hourly cost higher than the listed $0.30/hr for extended recordings, marked for human judgment on the effective cost per use case.