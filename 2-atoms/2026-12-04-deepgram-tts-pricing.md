---
id: 2026-12-04-deepgram-tts-pricing
type: atom
certainty: solid
sources: [sources/2026-12-04-deepgram-pricing.md]
links: ["[[2026-12-04-deepgram-stt-pricing]]", "[[2026-12-04-deepgram-voice-agent]]"]
---

## Claim

Deepgram Flux TTS costs $0.0450/1k characters (pay-as-you-go) and Aura-2 costs $0.030/1k characters; billing is per 1,000 characters of input text, with Aura-1 at $0.0150/1k characters.

## Why It Matters

The pricing tiered by voice quality (Aura-1 cheapest, Aura-2 mid, Flux highest) lets developers balance cost and naturalness; per-1k-character billing is straightforward for text-heavy applications like reading articles or generating personalized audio.

## [FRICTION]

> [[2026-12-04-deepgram-voice-agent]] bundles STT + managed LLM + TTS at a per-minute rate that may be cheaper than separate STT + TTS purchases for voice-first applications. Both can be true: TTS alone is appropriate for text-to-audio needs, while Voice Agent suits end-to-end conversational pipelines. No silent overwrite — marked for human judgment on architecture choice.