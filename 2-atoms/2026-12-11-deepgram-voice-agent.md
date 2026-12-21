---
id: 2026-12-11-deepgram-voice-agent
type: atom
certainty: solid
sources: [sources/2026-12-11-deepgram-pricing.md]
links: ["[[2026-12-11-deepgram-stt-rates]]", "[[2026-12-11-deepgram-tts]]"]
---

## Claim

**Voice Agent pricing** (billed per minute of WebSocket connection time; one rate covers STT, managed language model, and TTL):
- Standard: $0.075/min (Pay as you go) / $0.068/min (Growth)
- Standard, BYO TTS: $0.065/min (Pay as you go) / $0.051/min (Growth)
- Custom, BYO LLM: $0.065/min (Pay as you go) / $0.059/min (Growth)
- Custom, BYO LLM and TTS: $0.050/min (Pay as you go) / $0.041/min (Growth)
- Advanced: $0.163/min (Pay as you go) / $0.146/min (Growth)
- Advanced, BYO TTS: $0.122/min (Pay as you go) / $0.110/min (Growth)
- Custom: Contact sales

## Why It Matters

Bringing your own LLM or TTS provider reduces per-minute costs significantly — Custom BYO LLM and TTS is 38% cheaper than Standard on Pay as you go. The "one rate" model simplifies billing for typical use cases, but advanced features like sentiment analysis or intent recognition add substantial cost premiums. For high-concurrency applications, Growth plan concurrency limits (up to 60 in North America, up to 45 in Europe/Australia/India) directly impact maximum throughput.

## [FRICTION]

> [[2026-12-10-deepgram-voice-agent]] (if exists) claims a different rate structure where BYO TTS is not available at the quoted tiers. This note's rate chart includes BYO TTS tiers. Both cannot be simultaneously correct for the same plan offerings. Marked for judgment human, not auto-resolved.