---
id: 2026-11-29-deepgram-multichannel-billing
type: atom
certainty: solid
sources: [sources/2026-11-29-deepgram-pricing.md]
links: ["[[2026-11-29-deepgram-stt-rates]]", "[[2026-11-29-deepgram-plan-comparison]]"]
---

## Claim

Deepgram multichannel audio bills by total processed duration across all channels, not per channel. For example, a 10-minute stereo recording = 20 minutes of billed audio. This applies to both STT and Voice Agent products. There is no silence rounding — billing is per second of processed audio. The Growth plan's concurrency limits, if exceeded, cause requests to be queued or rejected, with overages billed at Growth rate plus 10% charged weekly on Mondays.

## Why It Matters

The total-duration billing model means stereo or multi-channel recordings effectively double the cost compared to single-channel audio at the same duration. Users with multichannel needs should account for this in their budgeting, particularly for interview recordings, focus groups, or stereo music analysis. The no-silence-rounding policy benefits users with audio containing pauses, but the multichannel multiplier can offset this advantage for recordings with multiple speakers or channels.

## [FRICTION]

> [[2026-11-11-deepgram-multichannel-billing.md]] (written yesterday) states "Multichannel audio: By total processed duration (e.g., 10-min stereo = 20 min)" and [[2026-11-11-deepgram-no-rounding-no-minimum.md]] states "Silence rounding: No. Billing is per second of processed audio" — both matching this 11-29 capture. No friction: all atoms agree on the multichannel billing and silence rounding policies. The only addition is the concurrency overage detail (10% premium, charged Mondays) which 11-29 includes but 11-11 does not. All are accurate; no conflict.
