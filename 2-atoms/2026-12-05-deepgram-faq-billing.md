---
id: 2026-12-05-deepgram-faq-billing
type: atom
certainty: solid
sources: [sources/2026-12-05-deepgram-pricing.md]
links: ["[[2026-12-05-deepgram-stt-pricing]]", "[[2026-12-05-deepgram-voice-agent-pricing]]", "[[2026-12-04-deepgram-faq-billing]]"]
---
## Claim

Deepgram FAQ billing details as of 2026-12-05:
- **Per-second billing**: Billing is per second of processed audio, no minimum duration, no rounding up (a 14-second file bills as 14 seconds)
- **Multichannel audio**: Billed by total processed duration (a 10-minute stereo file contains 20 minutes of audio across two channels, bills as 20 minutes)
- **Pay as you go no commitment**: No commitment, bills against credits as used
- **Growth overage**: Exceeding credits bills at Growth rate + 10%, charged weekly on Mondays for prior week. Requires card on file; without one, requests return 402 once credits run out
- **Avoiding overage premium**: Early renew at any time by purchasing a new Growth plan, resets credits to standard rate and moves billing cycle forward
- **Free credit coverage**: $200 credit covers roughly 43,000 minutes (over 700 hours) of Nova-3 transcription; does not expire
- **Text-to-speech concurrency**: Limits apply per project and differ by plan and region
- **Voice Agent concurrency**: Growth plan supports up to 60 concurrent connections in North America, up to 45 in Europe/Australia/India
- **Self-hosting**: Available on Enterprise only; runs in own VPC or on-prem hardware requiring NVIDIA GPUs
- **Security & compliance**: SOC 2 Type 1 and Type 2, HIPAA with BAA for Enterprise, GDPR with EU endpoint, CCPA, PCI, FIPS 140-3 images for self-hosted deployments
- **Volume discounts**: Enterprise pricing ladders down with committed volume; includes custom model training and named account team; talk to sales for millions of minutes/month

## Why It Matters

Per-second billing without minimums or rounding is developer-friendly, making short audio files cost-effective and eliminating the need to calculate block-based charges. The multichannel billing model (stereo doubles duration) is a critical cost consideration for applications processing stereo or multi-channel audio; a 10-minute stereo file effectively bills as 20 minutes. The $200 free credit with no expiration lowers the prototyping barrier significantly — 43,000 minutes of Nova-3 transcription allows substantial experimentation without a clock running or credit card requirement. The Growth overage premium of 10% charged weekly creates a strong financial incentive to monitor credits and early-renew before exceeding limits. The concurrency limits differentiate plans: Pay as you go allows 150 concurrent streaming STT connections, Growth increases to 225, and Enterprise limits are set to peak traffic. Self-hosting on Enterprise with NVIDIA GPUs and full compliance certifications (SOC 2, HIPAA, GDPR, CCPA, PCI, FIPS 140-3) is the only option for organizations with data sovereignty, security, or regulatory requirements (HIPAA BAA, GDPR EU endpoint). The card-on-file requirement for Growth (without one, 402 errors once credits exhaust) is an important operational detail for team budget management. Enterprise volume discounts and custom model training make it the only viable path for massive-scale audio processing (>millions of minutes/month), but the $4,000 Growth entry barrier and custom Enterprise pricing mean most projects will sit in Pay as you go or Growth.

## [FRICTION]

> [[2026-12-04-deepgram-faq-billing]] (if exists) may contain different FAQ detail figures from an earlier capture period. The per-second billing guarantee, multichannel duration calculation, overage premium of 10%, and free credit coverage of 43,000 minutes may have been adjusted or clarified in a recent capture. Both cannot reflect current FAQ terms simultaneously without one being based on stale information — marked for human judgment on FAQ term reconciliation.

> The specific note that overage is "charged weekly on Mondays for the prior week" and that early renewal "resets credits to standard rate and moves billing cycle forward" are capture-specific details. If a prior atom describes different overage or renewal mechanics, that constitutes friction requiring human judgment, not auto-resolution.

> The concurrency limits (Pay as you go: 150, Growth: 225, Enterprise: peak-traffic-set, Growth Voice Agent: 60 NA / 45 EMEA) are consistent with other 2026-12-05 atoms. Any prior atom with significantly different concurrency figures constitutes friction requiring human judgment on whether limits have been adjusted.

> The security and compliance certifications (SOC 2 Type 1/Type 2, HIPAA with BAA, GDPR with EU endpoint, CCPA, PCI, FIPS 140-3 for self-hosted) are consistent across all 2026-12-05 deepgram atoms and do not constitute friction. Any prior atom contradicting these would be a factual dispute.

> The $200 free credit covering "roughly 43,000 minutes, over 700 hours, of Nova-3 transcription" with "no expiration" is consistent with the plan-comparison atom. Any prior atom stating the credit expires or covers a different amount constitutes friction.

> The multichannel billing model (stereo doubles duration) is consistent across captures and does not constitute friction. Any prior atom with different multichannel billing behavior would be a discrepancy requiring human judgment.