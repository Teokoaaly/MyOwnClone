---
id: 2026-12-05-deepgram-voice-agent-pricing
type: atom
certainty: solid
sources: [sources/2026-12-05-deepgram-pricing.md]
links: ["[[2026-12-05-deepgram-stt-pricing]]", "[[2026-12-05-deepgram-tts-pricing]]", "[[2026-12-04-deepgram-voice-agent]]"]
---
## Claim

Deepgram Voice Agent pricing for 2026-12-05:
- **Standard**: $0.075/min (Pay as you go), $0.068/min (Growth)
- **Standard, BYO TTS**: $0.056/min (Pay as you go), $0.051/min (Growth)
- **Custom, BYO LLM**: $0.065/min (Pay as you go), $0.059/min (Growth)
- **Custom, BYO LLM and TTS**: $0.050/min (Pay as you go), $0.040/min (Growth)
- **Advanced**: $0.163/min (Pay as you go), $0.146/min (Growth)
- **Advanced, BYO TTS**: $0.122/min (Pay as you go), $0.110/min (Growth)
- **Custom**: Contact sales only

Voice Agent is calculated on WebSocket connection time. Concurrency limits apply per project and differ by plan and region. On Growth, Voice Agent concurrency is up to 60 in North America and up to 45 in Europe, Australia, and India.

## Why It Matters

The BYO (Bring Your Own) options create meaningful cost savings: BYO TTS reduces Standard by $0.019/min (25%), BYO LLM reduces Custom BYO LLM by $0.006/min (9%), and BYO LLM and TTS together reduce Custom by $0.010/min (17%). The Advanced tier at $0.163/min (Pay as you go) includes a managed language model and TTS, representing a premium convenience option; bringing your own components can cut costs by 20-38% depending on the tier. For real-time conversational agents where WebSocket connection time is the billing unit, the Growth plan's 9-15% discount plus higher concurrency limits (60 NA / 45 EMEA) makes it significantly more cost-effective than Pay as you go for production deployments. The Custom tier at $0.050/min with BYO LLM and TTS represents the lowest effective rate for voice AI pipelines, but requires significant engineering effort to integrate separate STT, LLM, and TTS components.

## [FRICTION]

> [[2026-12-04-deepgram-voice-agent]] (written 2026-12-04) lists identical Voice Agent rates: Standard at $0.075/min (Pay as you go) and $0.068/min (Growth), Standard BYO TTS at $0.056/min and $0.051/min, Custom BYO LLM at $0.065/min and $0.059/min, Custom BYO LLM and TTS at $0.050/min and $0.040/min, Advanced at $0.163/min and $0.146/min, Advanced BYO TTS at $0.122/min and $0.110/min. No friction on the rate figures themselves — they match the 2026-12-05 capture exactly.

> The concurrency limits noted here (Growth: 60 in North America, 45 in Europe/Australia/India) may differ from prior captures. If a prior atom lists different concurrency limits for the Growth plan, that constitutes friction requiring human judgment on whether limits have been adjusted or the prior information was inaccurate.

> Any prior atom with different Voice Agent per-minute rates from before the 2026-12-05 capture constitutes a friction point requiring human judgment, not auto-resolution. The consistent tier structure and BYO discount percentages across captures suggests the pricing model itself is stable, even if individual rate digits may have shifted slightly.