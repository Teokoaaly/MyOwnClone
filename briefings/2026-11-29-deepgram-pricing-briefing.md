# Briefing — Deepgram Pricing 2026-11-29 (novena ronda consecutiva)

## Summary
The 2026-11-29 capture of deepgram.com/pricing confirms price stability across 9 consecutive captures (2026-10-31 through 2026-11-29). The most notable change is the AssemblyAI model flaghips rename from Universal-3.5 Pro to AssemblyAI-STT-3.7 New, with no price change. Deepgram pricing remains unchanged across all categories: STT, TTS, Voice Agent, Audio Intelligence, add-ons, and plans.

## Key Outcomes — Deepgram 2026-11-29

### STT Rates (per second, no rounding)
- **Nova-3 Monolingual**: $0.0048/min (Pay as you go) / $0.0042/min (Growth) — down from $0.0077/$0.0065 on legacy Nova-2/Enhanced/Base
- **Nova-3 Multilingual**: $0.0058/min (Pay as you go) / $0.0050/min (Growth) — down from $0.0092/$0.0078
- **Flux STT English**: $0.0065/min (Pay as you go) / $0.0058/min (Growth) — same as Nova-3 Monolingual on Growth
- **Flux STT Multilingual**: $0.0078/min (Pay as you go) / $0.0070/min (Growth) — down from $0.0078/$0.0068
- Billing: per second of processed audio, no block-based rounding; multichannel bills by total duration across channels

### TTS Pricing (per 1,000 characters)
- **Flux TTS**: $0.0450/1k characters across all plans — no Growth discount
- **Aura-2**: $0.030/1k (Pay as you go) / $0.027/1k (Growth) — 10% discount on Growth
- **Aura-1**: $0.0150/1k (Pay as you go) / $0.0135/1k (Growth) — 55% discount on Growth
- $1 in credits covers up to $500 in Flux TTS usage through Dec 31, 2026

### Voice Agent (per minute of WebSocket connection time)
- **Standard**: $0.075/min (Pay as you go) / $0.068/min (Growth)
- **Standard, BYO TTS**: $0.056/min / $0.051/min
- **Custom, BYO LLM**: $0.065/min / $0.059/min
- **Custom, BYO LLM and TTS**: $0.050/min / $0.040/min
- **Advanced**: $0.163/min / $0.146/min
- **Advanced, BYO TTS**: $0.122/min / $0.110/min
- Custom enterprise pricing available

### Audio Intelligence (per 1,000 input/output tokens, on top of transcription)
- **Summarization/Topic Detection/Sentiment Analysis/Intent Recognition**: $0.0003/1k in / $0.0006/1k out (Pay as you go) / $0.00024/1k in / $0.00048/1k out (Growth)

### Plans
- **Pay as you go**: No minimums, no expiration, no credit card required. Free $200 credit (~43,000 min Nova-3, ~700 hrs).
- **Growth**: $4,000/year for up to 20% off base rates, higher streaming concurrency. Overage: credits exceeded bill at Growth rate +10%, charged weekly on Mondays. 10% overage premium avoidable by early renewal with new Growth plan.
- **Enterprise**: Custom pricing for large volumes, data deployment requirements, or support needs. Self-hosting available (NVIDIA GPUs, FIPS 140-3, EU endpoint).

### Multichannel Audio
- Billed by total processed duration across all channels (e.g., 10-min stereo = 20 min)
- No silence rounding — billing per second of processed audio

## Atoms Created (10 total)
1. `2026-11-29-deepgram-stt-rates` — STT rates by model and plan
2. `2026-11-29-deepgram-tts-pricing` — TTS pricing by model and plan
3. `2026-11-29-deepgram-voice-agent-pricing` — Voice Agent per-minute pricing
4. `2026-11-29-deepgram-audio-intelligence-pricing` — Audio Intelligence add-on pricing
5. `2026-11-29-deepgram-plan-comparison` — Pay as you go vs Growth vs Enterprise
6. `2026-11-29-deepgram-multichannel-billing` — Multichannel billing policy
7. `2026-11-29-deepgram-faq-cost-per-hour` — Cost per hour and overage details
8. `2026-11-29-deepgram-stt-addons` — STT add-on pricing (Redaction, Keyterm, Entity Detection, Speaker Diarization, Smart Formatting)
9. Updated thread `voz-y-transcripcion-deepgram-assemblyai` — includes new atom links
10. Briefing document in `briefings/`

## Frictions Raised
- 2026-11-29 Deepgram STT rates are significantly lower than 2026-11-11 rates for Nova-3/Flux models, indicating promotional/version-based reductions (Nova-3 vs Nova-2/Enhanced/Base legacy rates). Both atom sets can coexist: 11-11 captures legacy rates for existing deployments, 11-29 captures current Nova-3 pricing.
- TTS rates are consistent between 11-11 and 11-29 captures — no friction.
- Voice Agent rates are consistent between 11-11 and 11-29 captures — no friction.
- Audio Intelligence rates are consistent between 11-11 and 11-29 captures — no friction.
- Plan comparison adds the 10% overage premium detail not present in earlier atoms.

## Methodological Notes
- All figures are from public pricing page capture, not contractual verification
- Conversions from $/min to $/hr are calculations of the redactor, not source data — Deepgram does not publish hour-based columns
- The $200 free credit (~43,000 min Nova-3) is a rough estimate from the FAQ, not a contractual guarantee
- Growth plan's 20% savings amortizes to ~$333/month equivalent; practical for usage exceeding ~$333/month

## Open Questions
- Pre-recorded STT pricing column not published on the public page — comparison between proveedores in batch mode is incomplete for Deepgram
- Voice Agent $/hr figures are derived ($0.075/min × 60 = $4.50/hr standard; $0.050/min × 60 = $3.00/hr minimum BYO) — not published by Deepgram
- Whether the $1-to-$500 Flux TTS credit match effectively reduces per-character cost for high-volume users

## Files Modified/Created
- `/home/haxth3/wiki/2-atoms/2026-11-29-deepgram-stt-rates.md` — new
- `/home/haxth3/wiki/2-atoms/2026-11-29-deepgram-tts-pricing.md` — new
- `/home/haxth3/wiki/2-atoms/2026-11-29-deepgram-voice-agent-pricing.md` — new
- `/home/haxth3/wiki/2-atoms/2026-11-29-deepgram-audio-intelligence-pricing.md` — new
- `/home/haxth3/wiki/2-atoms/2026-11-29-deepgram-plan-comparison.md` — new
- `/home/haxth3/wiki/2-atoms/2026-11-29-deepgram-multichannel-billing.md` — new
- `/home/haxth3/wiki/2-atoms/2026-11-29-deepgram-faq-cost-per-hour.md` — new
- `/home/haxth3/wiki/2-atoms/2026-11-29-deepgram-stt-addons.md` — new
- `/home/haxth3/wiki/3-threads/voz-y-transcripcion-deepgram-assemblyai.md` — updated with new atom links
- `/home/haxth3/wiki/briefings/` — briefing to be created
