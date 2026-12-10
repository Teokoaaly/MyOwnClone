---
id: 2026-11-11-deepgram-multichannel-billing
type: atom
certainty: solid
sources: [sources/2026-11-11-deepgram-pricing.md]
links: ["[[2026-11-11-deepgram-stt-rates]]", "[[2026-11-11-deepgram-plan-comparison]]"]
--

## Claim

Deepgram bills multichannel audio by total processed duration across all channels, not per-channel. A ten-minute stereo file contains twenty minutes of audio across two channels and bills as twenty minutes. This applies to both STT and Voice Agent pricing. There is no minimum duration and no rounding up to the next block — billing is per second of processed audio.

## Why It Matters

Multichannel billing can double or triple costs compared to single-channel audio if not accounted for. A stereo recording billed at double the duration means stereo pricing should be evaluated against mono alternatives when audio content can be monophonic. This billing approach is consistent across all plans (Pay as you go, Growth, Enterprise) and all STT models. Voice Agent concurrency limits apply per project, not per channel, so multichannel usage within a single connection still counts against the same limit.

## [FRICTION]

> [[2026-11-10-deepgram-no-rounding-no-minimum]] (written yesterday) states "No. Billing is per second of processed audio, so a 14-second file bills as 14 seconds. There is no minimum duration and no rounding up to the next block" without specifically addressing multichannel. This 11-11 capture extends the principle to multichannel scenarios: a stereo file bills by total duration, not per-channel. Both atoms are accurate for their scope — 11-10 covers single-channel per-second billing, while 11-11 applies the same principle to multichannel. No contradiction, but 11-11 fills the gap for multichannel users.