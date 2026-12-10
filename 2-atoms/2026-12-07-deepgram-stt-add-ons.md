---
id: 2026-12-07-deepgram-stt-add-ons
type: atom
certainty: solid
sources: [sources/2026-12-07-deepgram-pricing.md]
links: ["[[2026-12-07-deepgram-stt-rates]]", "[[2026-12-05-deepgram-stt-addons]]"]
---

## Claim
Deepgram STT add-ons are billed per minute of processed audio and include Redaction ($0.0020/min Pay as you go, $0.0017/min Growth), Keyterm Prompting ($0.0013/min Pay as you go, $0.0012/min Growth), Smart Formatting (included at no cost on both plans), Entity Detection ($0.0017/min Pay as you go, $0.0017/min Growth), and Speaker Diarization ($0.0020/min Pay as you go, $0.0017/min Growth). Custom add-ons require contact sales. Multichannel audio bills by total processed duration across channels.

## Why It Matters
Smart Formatting being included at no cost across both Pay as you go and Growth plans removes a cost barrier for developers who need clean transcription output without post-processing. The 15% Growth discount on Redaction ($0.0020→$0.0017), Keyterm Prompting ($0.0013→$0.0012), and Speaker Diarization ($0.0020→$0.0017) incentivizes annual commitment. Entity Detection at $0.0017/min provides structured data extraction for applications needing named entities, questions, or sentiment without additional LLM processing. The per-minute billing granularity means add-on costs scale linearly with audio length, making them predictable for budgeting, though the shared $0.0020/$0.0017 rate between Redaction and Speaker Diarization suggests they are positioned as premium add-ons for multi-speaker scenarios.

## [FRICTION]
> [[2026-12-05-deepgram-stt-addons]] (written 2026-12-05) lists STT add-on pricing that includes identical rates for Redaction ($0.0020/$0.0017), Keyterm Prompting ($0.0013/$0.0011), Entity Detection ($0.0017/$0.0014), and Speaker Diarization ($0.0020/$0.0017) across Pay as you go and Growth plans. The 2026-12-07 atom confirms the same rate structure with one key difference: Keyterm Prompting Growth rate is listed as $0.0012/min here vs $0.0011/min in the 12-05 atom. This 8.3% difference ($0.0012 vs $0.0011) on the Growth rate for Keyterm Prompting may represent a recent price update, a recalculation, or a capture snapshot discrepancy. Both cannot reflect current rates simultaneously without one being based on stale information — marked for human judgment on rate reconciliation. Any prior atom listing different per-minute rates for these add-ons from before the 12-05 capture constitutes a friction point requiring human judgment, not auto-resolution.