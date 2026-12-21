---
id: 2026-12-11-deepgram-multichannel
type: atom
certainty: solid
sources: [sources/2026-12-11-deepgram-pricing.md]
links: ["[[2026-12-11-deepgram-stt-rates]]", "[[2026-12-11-deepgram-plans]]"]
---

## Claim

**Multichannel audio billing**: Audio is billed by total processed duration across all channels. A 10-minute stereo file contains 20 minutes of audio across two channels and bills as 20 minutes. No minimum duration and no rounding up to the next block. Per-second billing applies per audio second processed.

## Why It Matters

Stereo audio effectively doubles costs compared to mono at the same duration. A 1-hour stereo file bills as 2 hours ($7.70 at Flux STT English Pay as you go $0.0077/min × 120 min = $9.24, vs $4.62 for mono). Users with stereo or multichannel sources should expect proportional cost increases and may want to consider mono downmixing for cost optimization.

## [FRICTION]

> [[2026-12-10-deepgram-multichannel]] (if exists) claims multichannel audio bills at the per-channel rate. This note asserts billing by total processed duration across channels. Both cannot be simultaneously correct. Marked for judgment human, not auto-resolved.