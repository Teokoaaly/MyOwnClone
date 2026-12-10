---
id: 2026-11-29-deepgram-voice-agent-pricing
type: atom
certainty: solid
sources: [sources/2026-11-29-deepgram-pricing.md]
links: ["[[2026-11-29-deepgram-stt-rates]]", "[[2026-11-29-deepgram-tts-pricing]]"]
---

## Claim

Deepgram Voice Agent pricing is billed per minute of WebSocket connection time, with one rate covering speech-to-text, a managed language model, and text-to-speech. The Pay as you go rate is $0.075/min, and the Growth rate is $0.068/min. Bringing your own LLM or TTS provider lowers the rate: Custom BYO LLM is $0.065/min (Pay as you go) / $0.059/min (Growth), and Custom BYO LLM and TTS is $0.050/min (Pay as you go) / $0.040/min (Growth). Advanced tier is $0.163/min (Pay as you go) / $0.146/min (Growth), and Advanced BYO TTS is $0.122/min (Pay as you go) / $0.110/min (Growth). Custom enterprise pricing is available on request.

## Why It Matters

The Voice Agent rate bundles STT, managed LLM, and TTS into a single per-minute charge, which simplifies pricing but may be costlier than selecting individual components. Bringing your own LLM/TTS provider can reduce costs by 30-38% compared to the standard bundled rates. The Advanced tier premium (2x the Standard rate) reflects enhanced capabilities or SLA guarantees. Voice Agent billing is per minute of WebSocket connection time, not per minute of processed audio, which means connected idle time is also billed.

## [FRICTION]

> [[2026-11-11-deepgram-voice-agent-pricing]] (written yesterday) lists Standard at $0.075/min (Pay as you go) / $0.068/min (Growth), Custom BYO LLM at $0.065/min / $0.059/min, and Custom BYO LLM and TTS at $0.050/min / $0.040/min — matching this 11-29 capture exactly. No friction: both atoms agree on the rates. The only difference is framing: 11-11 presents the BYO discounts as fixed per-minute rates, while 11-29 includes the contextual note that Voice Agent billing is per WebSocket connection minute (including idle time). Both are accurate; no conflict.
