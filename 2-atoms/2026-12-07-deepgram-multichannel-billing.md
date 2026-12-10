---
id: 2026-12-07-deepgram-multichannel-billing
type: atom
certainty: solid
sources: [sources/2026-12-07-deepgram-pricing.md]
links: ["[[2026-12-07-deepgram-billing-second]]", "[[2026-12-05-deepgram-plan-comparison]]"]
---

## Claim
Deepgram multichannel audio is billed by total processed duration across all channels. A 10-minute stereo file contains 20 minutes of audio across two channels and bills as 20 minutes. This applies to STT, add-ons, and Voice Agent concurrency considerations. The total-duration billing model means stereo or multi-channel audio effectively doubles the cost compared to single-channel audio of the same real-time duration.

## Why It Matters
The multichannel billing model is a critical cost consideration for applications processing stereo or multi-channel audio, as a 10-minute stereo file bills as 20 minutes, effectively doubling the audio cost. Developers building spatial audio, music recording, or multi-microphone meeting transcription applications must account for this billing model when budgeting, as the cost per real-minute of audio is 2x for stereo vs. mono. The model applies consistently across STT base rates, add-on features (Redaction, Keyterm Prompting, etc.), and Voice Agent connection time, making it a foundational pricing detail that affects every cost calculation for multi-channel content.

## [FRICTION]
> [[2026-12-05-deepgram-plan-comparison]] (written 2026-12-05) describes the same multichannel billing model: "Multichannel audio billed by total processed duration (e.g., 10-minute stereo file bills as 20 minutes)." Both atoms confirm the identical multichannel billing behavior across consecutive captures, confirming model stability — no contradiction. Any prior atom describing per-channel billing, per-stream billing, or a different multichannel aggregation method (e.g., averaging, channel-selective billing) would constitute a factual friction point requiring human judgment on whether the prior atom was describing a different pricing tier or a different speech AI provider entirely.