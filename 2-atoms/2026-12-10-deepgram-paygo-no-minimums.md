---
id: 2026-12-10-deepgram-paygo-no-minimums
type: atom
certainty: solid
sources: [sources/2026-12-10-deepgram-pricing.md]
links: ["[[2026-12-10-deepgram-free-credit]]", "[[2026-12-10-deepgram-growth-plan]]", "[[2026-12-10-deepgram-concurrency]]"]
---

## Claim

**Pay as you go** pricing has no minimums, no expiration, and no credit card required to start. Users are billed per second of processed audio with no block-based rounding for normal audio requests.

## Why It Matters

Per-second billing with no minimums significantly reduces costs for short or intermittent workloads compared to hourly or block-based pricing models. The absence of a credit card requirement removes friction for initial signup and experimentation.

## [FRICTION]

> Per-second billing means a 14-second file bills exactly as 14 seconds with no minimum duration and no rounding up. However, multichannel audio bills by total processed duration across channels — a 10-minute stereo file contains 20 minutes of audio across two channels and bills as 20 minutes, which can be unexpected for users accustomed to single-channel billing.
