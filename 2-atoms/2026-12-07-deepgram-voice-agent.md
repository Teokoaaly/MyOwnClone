---
id: 2026-12-07-deepgram-voice-agent
type: atom
certainty: solid
sources: [sources/2026-12-07-deepgram-pricing.md]
links: ["[[2026-12-07-deepgram-stt-rates]]", "[[2026-12-05-deepgram-plan-comparison]]"]
---

## Claim
Deepgram Voice Agent is billed per minute of WebSocket connection time. One rate covers speech-to-text, a managed language model, and text-to-speech. Bringing your own LLM or TTS provider moves you to a lower tier: Standard BYO TTS at $0.065/min, Custom BYO LLM at $0.065/min, Custom BYO LLM and TTS at $0.050/min on Pay as you go. Growth rates are $0.068/min (Standard), $0.051/min (Standard BYO TTS), $0.059/min (Custom BYO LLM), $0.041/min (Custom BYO LLM and TTS). Voice Agent concurrency is up to 60 in North America and up to 45 in Europe, Australia, and India on Growth. Advanced tier at $0.163/min (Pay as you go) / $0.146/min (Growth) offers the highest capability tier.

## Why It Matters
The single-rate Voice Agent model simplifying STT + managed LLM + TTS into one per-minute charge is convenient for prototyping and small applications, but bringing your own LLM or TTS can reduce costs by 13-38% depending on the tier. The regional concurrency disparity (60 NA vs 45 EU/Australia/India) means global applications must account for lower caps in non-NA regions when scaling Voice Agent deployments. The Advanced tier at $0.163/min (Pay as you go) / $0.146/min (Growth) encompasses the full pipeline and is appropriate for demanding real-time voice interfaces that need the highest-capability model, though at a significant per-minute cost that becomes substantial at scale.

## [FRICTION]
> [[2026-12-05-deepgram-plan-comparison]] (written 2026-12-05) describes Voice Agent pricing with identical per-minute rates and tier structure across Pay as you go and Growth. The 2026-12-07 atom adds the critical regional concurrency detail (60 NA / 45 EU/Australia/India) which may not have been explicitly stated in the 12-05 atom. If the 12-05 atom implied uniform global concurrency, this regional breakdown difference may constitute a friction point requiring human judgment on whether the 12-05 atom omitted the regional detail or the 12-07 atom added new regional specificity based on updated knowledge. Any prior atom describing different concurrency limits or different tier naming conventions would constitute a factual friction point requiring human judgment, not auto-resolution.