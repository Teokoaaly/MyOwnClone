---
id: 2026-12-20-deepgram-voice-agent-precio
type: atom
certainty: solid
sources: [sources/2026-12-20-deepgram-pricing-scalable-speech-to-text-text-to-speech-voice-agent-apis-5.md]
links: ["[[2026-12-13-deepgram-voice-agent]]", "[[2026-11-10-deepgram-no-rounding-no-minimum]]"]
---

## Claim

**Voice Agent pricing: $0.075/minute on Pay as you go.** One rate covering speech-to-text, a managed language model, and text-to-speech. Billed per minute of WebSocket connection time. Concurrency limits: Growth up to 60 in North America, up to 45 in Europe/Australia/India. Pay as you go allows 150 concurrent streaming speech-to-text connections.

## Why It Matters

Voice Agent consolidates three components (STT, managed LLM, and TTS) into a single per-minute rate, simplifying pricing compared to assembling these pieces separately from different providers. At $0.075/min ($4.50/hour), the PAYG rate provides a simple entry point for voice agent development. The BYO TTOption at $0.056/min, BYO LLM at $0.065/min, and BYO LLM and TTS at $0.050/min offer progressive cost savings of 13-33% for users who want to bring their own components. Concurrency limits define the maximum simultaneous active Voice Agent connections per project, affecting architectural decisions for real-time applications. This pricing structure is consistent with the 2026-12-13 capture, confirming no changes to the Voice Agent rate.

## [FRICTION]

(No friction — Voice Agent pricing at $0.075/minute PAYG is consistent with the 2026-12-13 capture and prior captures. Rate has remained stable across multiple capture windows.)