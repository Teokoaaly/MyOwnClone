---
id: 2026-11-11-deepgram-voice-agent-pricing
type: atom
certainty: solid
sources: [sources/2026-11-11-deepgram-pricing.md]
links: ["[[2026-11-11-deepgram-stt-rates]]", "[[2026-11-11-deepgram-tts-pricing]]"]
--

## Claim

Deepgram Voice Agent pricing is calculated per minute of WebSocket connection time, with one rate covering speech-to-text, a managed language model, and text-to-speech. Standard is $0.075/min (Pay as you go) / $0.068/min (Growth). Standard with BYO TTS is $0.065/min / $0.051/min. Custom with BYO LLM is $0.065/min / $0.059/min. Custom with BYO LLM and TTS is $0.050/min / $0.041/min. Advanced is $0.163/min / $0.146/min. Advanced with BYO TTS is $0.122/min / $0.110/min. Custom enterprise requires contacting sales.

## Why It Matters

Bringing your own LLM or TTS provider can reduce per-minute costs by 13-38% compared to the standard managed bundle. The Advanced tier is 2.2x the Standard rate on Pay as you go and 2.1x on Growth. Concurrency limits differ by plan: up to 150 concurrent streaming STT connections on Pay as you go, 225 on Growth, and Enterprise limits set to peak traffic. Voice Agent billing is based on WebSocket connection time, not processed audio duration, so idle connection time is billed.

## [FRICTION]

> [[2026-11-10-deepgram-voice-agent-minuto]] (written yesterday) lists the same tier structure: Standard $0.075 / $0.068, Standard BYO TTS $0.065 / $0.051, Custom BYO LLM $0.065 / $0.059, Custom BYO LLM and TTS $0.050 / $0.041, Advanced $0.163 / $0.146, Advanced BYO TTS $0.122 / $0.110. This 11-11 capture confirms the exact same rates, so there is no factual friction. The contextual framing differs: 11-10 presented it as "Voice Agent por minuto" with the same tier table, while 11-11 includes the concurrency limit detail (150 on Pay as you go, 225 on Growth, Enterprise peak traffic) that was omitted from 11-10's summary. Both are accurate; the concurrency detail is supplementary, not contradictory.