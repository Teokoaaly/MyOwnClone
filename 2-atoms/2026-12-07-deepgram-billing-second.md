---
id: 2026-12-07-deepgram-billing-second
type: atom
certainty: solid
sources: [sources/2026-12-07-deepgram-pricing.md]
links: ["[[2026-12-07-deepgram-stt-rates]]", "[[2026-12-05-deepgram-plan-comparison]]"]
---

## Claim
Deepgram bills per second of processed audio with no minimum duration and no rounding up to the next block. A 14-second file bills as 14 seconds. This per-second granularity applies to STT, Voice Agent, and add-ons. Multichannel audio bills by total processed duration across channels (e.g., a 10-minute stereo file bills as 20 minutes).

## Why It Matters
Per-second billing without rounding or minimums favors applications with frequent short utterances or variable-duration audio, as there is no penalty for brief requests. The absence of a minimum duration means even 100ms requests are billed, unlike block-based rounding systems that would minimum-bill at 100ms, 500ms, or 1-second intervals. For multichannel audio, the total-duration billing model means stereo audio effectively doubles the cost (10-minute stereo = 20 minutes billed), which is a critical cost consideration for applications recording spatial audio, music, or multi-microphone setups. The per-second granularity also aligns with the add-on and Audio Intelligence per-token billing, enabling accurate total cost of ownership calculation.

## [FRICTION]
> [[2026-12-05-deepgram-plan-comparison]] (written 2026-12-05) describes per-second billing identically: "No minimum duration and no rounding up to the next block." Both atoms confirm the same billing granularity across consecutive captures, confirming billing stability — no contradiction. Any prior atom describing block-based rounding, minimum durations, or per-minute/minimum-block billing would constitute a factual friction point requiring human judgment on whether the prior atom was describing a different provider's system or an older Deepgram pricing tier that has since changed to per-second billing.