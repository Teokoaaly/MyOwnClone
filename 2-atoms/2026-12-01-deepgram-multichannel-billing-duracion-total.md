---
id: 2026-12-01-deepgram-multichannel-billing-duracion-total
type: atom
certainty: solid
sources: [sources/2026-12-01-deepgram-pricing.md]
links: ["[[2026-11-10-deepgram-no-rounding-no-minimum]]", "[[2026-11-29-deepgram-audio-intelligence-pricing]]"]
---

## Claim

Deepgram bills multichannel audio by total processed duration: a ten-minute stereo file contains twenty minutes of audio across two channels and bills as twenty minutes. This applies across all plans and products. Billing is per second of processed audio with no rounding to minimum blocks.

## Why It Matters

This billing model significantly impacts cost calculation for stereo or multichannel audio workflows. A project processing 10,000 ten-minute stereo files would be billed for 200,000 minutes (3,333 hours) rather than 100,000 minutes (1,667 hours), doubling the transcription cost. Users migrating from competitors who bill per-minimum-block (e.g., 1-minute or 30-second minimums) may see unexpected cost increases if they don't account for the channel multiplication. However, for applications already billing per-second, this represents no change in behavior. The model also means that audio post-production work, remixing, or channel splitting before submission can substantially affect total costs, making it important to understand channel handling in pipeline design.

## [FRICTION]

> [[2026-11-10-deepgram-no-rounding-no-minimum]] (written 2026-11-10) emphasizes that Deepgram "no cobra por silencio ni redondea el audio" — billing per second with no minimum. This is fully consistent with the 2026-12-01 capture's multichannel billing model, which also bills per second. No friction: both atoms agree on per-second billing without rounding. The only distinction is that 2026-11-10 focuses on single-channel audio duration, while 2026-12-01 extends the per-second model to multichannel by multiplying channels. Both principles coexist without contradiction.

---