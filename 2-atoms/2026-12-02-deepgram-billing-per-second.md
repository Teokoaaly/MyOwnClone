---
id: 2026-12-02-deepgram-billing-per-second
type: atom
certainty: solid
sources: [sources/2026-12-02-deepgram-pricing.md]
links: ["[[2026-12-02-deepgram-pay-as-you-go]]", "[[2026-12-02-deepgram-voice-agent]]"]
---

## Claim
Deepgram bills per second of processed audio with no minimum duration and no rounding up to the next block. A 14-second file bills as 14 seconds. This applies to STT, Voice Agent, and multichannel audio (billed by total processed duration across all channels, e.g., a ten-minute stereo file bills as twenty minutes).

## Why It Matters
Per-second billing without minimums or rounding favors workloads with variable or short audio durations, such as voice agents with interruptions, dictation sessions with short files, or many small audio files. Competitors that bill per-minute minimums or round to 30s/1min blocks can cost significantly more in these scenarios.

## [FRICTION]
> [[2026-11-10-deepgram-no-rounding-no-minimum]] (written 2026-11-10) states the same per-second billing policy: "No. Billing is per second of processed audio, so a 14-second file bills as 14 seconds. There is no minimum duration and no rounding up to the next block." The 2026-12-02 capture confirms this policy remains unchanged, so both atoms are accurate for their capture windows — no conflict, same published policy.