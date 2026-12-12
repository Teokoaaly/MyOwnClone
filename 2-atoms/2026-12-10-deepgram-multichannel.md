---
id: 2026-12-10-deepgram-multichannel
type: atom
certainty: solid
sources: [sources/2026-12-10-deepgram-pricing.md]
links: ["[[2026-12-10-deepgram-stt-basic]]"]
---

## Claim

**Multichannel audio** is billed by total processed duration across all channels. A 10-minute stereo file contains 20 minutes of audio across two channels and bills as 20 minutes. There is no minimum duration and no rounding up.

## Why It Matters

Users working with stereo or multi-channel audio must account for the channel multiplier in cost calculations. A stereo workflow effectively doubles the audio duration billed compared to single-channel assumptions.

## [FRICTION]

> A common assumption error: treating audio as single-channel when it is stereo. A 5-minute stereo recording bills as 10 minutes, not 5 minutes. For N-channel audio, billing scales linearly with channel count. This can lead to unexpected cost increases when migrating from mono to stereo workflows without adjusting budget expectations.
