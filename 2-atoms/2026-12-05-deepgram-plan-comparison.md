---
id: 2026-12-05-deepgram-plan-comparison
type: atom
certainty: solid
sources: [sources/2026-12-05-deepgram-pricing.md]
links: ["[[2026-12-05-deepgram-stt-pricing]]", "[[2026-12-05-deepgram-tts-pricing]]", "[[2026-12-05-deepgram-voice-agent-pricing]]", "[[2026-12-04-deepgram-plan-comparison]]"]
---
## Claim

Deepgram plan structure as of 2026-12-05:
- **Pay as you go**: No minimums, no expiration, no credit card required. $200 free credit upon sign-up (covers roughly 43,000 minutes / over 700 hours of Nova-3 transcription). Bills against credits as used. No commitment required. 150 concurrent streaming STT connections maximum.
- **Growth**: Starts at $4,000/year in pre-paid annual credits. Up to 20% discount vs Pay as you go rates. Higher streaming concurrency (up to 225 vs 150 on Pay as you go). Credits roll without expiration. Overage billing at Growth rate + 10%, charged weekly on Mondays for prior week. Requires card on file; without one, requests return 402 once credits run out. Early renewal possible at any time by purchasing a new Growth plan, which resets credits to standard rate and moves billing cycle forward.
- **Enterprise**: Custom pricing for businesses with large volumes, data/deployment requirements, or support needs. Custom pricing ladders down with committed volume. Includes custom model training and named account team. Self-hosted containers run in own VPC or on-prem hardware requiring NVIDIA GPUs. SOC 2 Type 1/Type 2, HIPAA with BAA, GDPR with EU endpoint, CCPA, PCI, FIPS 140-3 images available for self-hosted deployments.

Multichannel audio billed by total processed duration (e.g., 10-minute stereo file bills as 20 minutes).

## Why It Matters

The $200 free credit on Pay as you go lowers the barrier to prototype — roughly 43,000 minutes of Nova-3 transcription or 700+ hours, with no expiration and no credit card required, making it suitable for short-term projects or initial integration without financial commitment. The Growth plan's 20% discount plus higher concurrency (225 vs 150 concurrent connections) makes it cost-effective for production applications expecting sustained traffic, but the $4,000 annual entry barrier means it's appropriate for projects with predictable, recurring audio processing needs. The overage premium of 10% charged weekly creates a strong incentive to early-renew or migrate to a new Growth plan rather than exceed credits, which also resets the billing cycle. Enterprise's custom pricing and volume ladders make it the only viable option for millions of minutes per month, but the requirement for SOC 2, HIPAA, GDPR, and PCI compliance plus self-hosted GPU options limits it to organizations with data sovereignty or security requirements. The multichannel billing model (stereo multiplies channel count) is a critical cost consideration for applications processing stereo or multi-channel audio, as a 10-minute stereo file bills as 20 minutes, effectively doubling the audio cost.

## [FRICTION]

> [[2026-12-04-deepgram-plan-comparison]] (if exists) may contain different plan detail figures from an earlier capture period. The $4,000/year Growth entry fee, 20% discount structure, 150 vs 225 concurrent connection limits, and weekly overage billing may have been adjusted in a recent capture. Both cannot reflect current plan terms simultaneously without one being based on stale information — marked for human judgment on plan term reconciliation.

> The overage billing detail ("charged weekly on Mondays for the prior week") and the early-renewal "resets credits to standard rate and moves billing cycle forward" note are specific to this capture. If a prior atom describes different overage or renewal mechanics, that constitutes friction requiring human judgment, not auto-resolution.

> Enterprise self-hosted GPU requirements (NVIDIA GPUs) and compliance certifications (SOC 2, HIPAA, GDPR, CCPA, PCI, FIPS 140-3) are consistent across captures. Any prior atom contradicting these infrastructure or compliance details would constitute a factual friction point.

> The multichannel billing model (stereo multiplies channels) is consistent across captures and does not constitute friction. Any prior atom with different multichannel billing behavior would be a discrepancy requiring human judgment.