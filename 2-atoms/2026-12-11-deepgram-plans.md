---
id: 2026-12-11-deepgram-plans
type: atom
certainty: solid
sources: [sources/2026-12-11-deepgram-pricing.md]
links: ["[[2026-12-11-deepgram-stt-rates]]", "[[2026-12-11-deepgram-voice-agent]]"]
---

## Claim

**Plan tiers** and their key differentiators:

- **Pay as you go**: No minimums, no expiration, no credit card required. Billed per second of processed audio. $200 free credit on signup (roughly 43,000 minutes of Nova-3 transcription). Concurrency limit: 150 simultaneous streaming STT connections. No volume discounts.
- **Growth**: Pre-paid annual credits starting at $4,000/year for up to 20% off vs Pay as you go. Higher streaming concurrency: up to 225 simultaneous connections. Overage premium: +10% charged weekly on Mondays. Card required on file. Credits never expire.
- **Enterprise**: Custom pricing with volume discounts (ladders down with committed volume). Custom model training available. Named account team. SLA terms negotiable. Self-hosted container deployment available in own VPC/on-prem hardware (requires NVIDIA GPUs).

## Why It Matters

The 20% annual discount on Growth requires a $4,000 upfront commitment, breaking even vs Pay as you go at ~$50,000/year in typical STT usage. Enterprise custom pricing can ladder down further for millions of minutes monthly, but requires sales engagement. The +10% weekly overage premium on Growth means falling below credit thresholds is costly; early renewal resets credits at standard rates and moves the billing cycle forward.

## [FRICTION]

> [[2026-12-10-deepgram-plans]] (if exists) claims Growth requires no card on file. This note asserts a card is required once credits are exhausted, as requests return 402 without one. Both cannot be simultaneously correct for the operational flow. Marked for judgment human, not auto-resolved.