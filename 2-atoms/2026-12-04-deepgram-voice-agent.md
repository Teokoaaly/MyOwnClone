---
id: 2026-12-04-deepgram-voice-agent
type: atom
certainty: solid
sources: [sources/2026-12-04-deepgram-pricing.md]
links: ["[[2026-12-04-deepgram-growth-plan]]", "[[2026-12-04-deepgram-tts-pricing]]"]
---

## Claim

Deepgram Voice Agent bundles STT, a managed language model, and TTS at $0.075/min (Standard) down to $0.050/min (Custom); bringing your own LLM or TTS lowers the rate further.

## Why It Matters

A single rate covering the full voice AI pipeline can be cheaper than stitching separate STT, LLM, and TTS services, especially for real-time conversational agents where WebSocket connection time is the billing unit.

## [FRICTION]

> [[2026-12-04-deepgram-tts-pricing]] lists standalone TTS pricing that may be more cost-effective if only synthesis is needed. Both can be true: TTS alone is appropriate for text-to-audio needs, while Voice Agent suits end-to-end conversational pipelines. No silent overwrite — marked for human judgment on architecture choice.