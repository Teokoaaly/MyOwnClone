---
id: 2026-12-10-deepgram-concurrency
type: atom
certainty: solid
sources: [sources/2026-12-10-deepgram-pricing.md]
links: ["[[2026-12-10-deepgram-paygo-no-minimums]]", "[[2026-12-10-deepgram-growth-plan]]", "[[2026-12-10-deepgram-voice-agent]]", "[[2026-12-10-deepgram-stt-basic]]"]
---

## Claim

**Concurrency limits**: Pay as you go allows 150 concurrent streaming speech-to-text connections. Growth plan allows 225 concurrent connections. Enterprise limits are set to peak traffic requirements.

## Why It Matters

Higher concurrency limits on Growth (225 vs 150) support heavier real-time workloads without queuing or rejection. Enterprise customers can tailor limits to their specific traffic patterns, ensuring reliability during traffic spikes.

## [FRICTION]

> Pay as you go's 150-connection limit may be insufficient for applications with bursty traffic or multiple simultaneous user sessions. Requests beyond the limit are queued or rejected without warning. Growth's 225-limit provides headroom for most growing applications, but sustained peak loads may still require Enterprise custom tuning.
