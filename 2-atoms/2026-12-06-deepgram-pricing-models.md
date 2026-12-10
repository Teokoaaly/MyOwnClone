---
id: 2026-12-06-deepgram-pricing-models
type: atom
certainty: solid
sources: [sources/2026-12-06-deepgram-com-292c5d184d.md]
links: ["[[2026-12-05-deepgram-plan-comparison]]", "[[2026-12-02-deepgram-pay-as-you-go]]"]
---

## Claim
Deepgram offers three pricing tiers: Pay as you go (no minimums, no expiration, no credit card required, $200 free credit covering ~43,000 minutes of Nova-3 transcription), Growth (starts at $4,000/year pre-paid annual credits for up to 20% discount vs Pay as you go, higher streaming concurrency up to 225, overage at Growth rate + 10% charged weekly), and Enterprise (custom pricing for large volumes, data/deployment requirements, or support needs, includes custom model training and named account team, self-hosted GPU containers require NVIDIA GPUs).

## Why It Matters
The Pay as you go tier lowers the barrier to entry for prototyping with its perpetual free credit and no commitment requirement. The Growth plan's 20% discount and higher concurrency (225 vs 150 connections) make it cost-effective for production workloads, but the $4,000 annual entry barrier limits it to projects with predictable, recurring audio processing. Enterprise custom pricing and volume ladders are the only viable option for millions of minutes per month, but compliance certifications (SOC 2 Type 1/Type 2, HIPAA with BAA, GDPR with EU endpoint, CCPA, PCI) and self-hosted GPU requirements constrain it to organizations with data sovereignty or security requirements.

## [FRICTION]
> [[2026-12-05-deepgram-plan-comparison]] (written 2026-12-05) outlines nearly identical plan structure: Pay as you go with $200 free credit, Growth at $4,000/year with 20% discount and 225 concurrency, and Enterprise with custom pricing and self-hosted GPU options. Both atoms describe the same tier framework from consecutive capture dates — no contradiction on the tier definitions themselves. However, the 2026-12-06 atom notes overage billing at "Growth rate + 10% charged weekly on Mondays for the prior week" as a specific mechanism, while the 12-05 atom references weekly overage charging without specifying the day. If the weekly billing day changed between captures, that constitutes a friction point requiring human judgment on billing cycle consistency.

> [[2026-12-02-deepgram-pay-as-you-go]] asserts the $200 credit covers "roughly 43,000 minutes (over 700 hours) of Nova-3 transcription" with "no expiration." The 2026-12-06 capture confirms the same credit coverage and expiration policy, so both atoms are accurate for their respective capture windows — no conflict, both reflect published Deepgram console figures.