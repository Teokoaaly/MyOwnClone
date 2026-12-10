---
id: 2026-11-30-deepgram-concurrency-limits
type: atom
certainty: solid
sources: [sources/2026-11-30-deepgram-pricing.md]
links: ["[[2026-11-11-deepgram-multichannel-billing]]", "[[2026-11-30-deepgram-free-credit-coverage]]"]
---

## Claim

Deepgram concurrency limits by plan: Pay as you go allows 150 concurrent streaming speech-to-text connections, Growth allows 225 concurrent connections, and Enterprise limits are set to your peak traffic requirements. Requests beyond the limit are queued or rejected.

## Why It Matters

Concurrency limits directly impact the ability to scale real-time voice applications. Pay as you go's 150-connection limit may suffice for small voice agents or prototyping, but growing applications may hit this ceiling. Growth's 225 limit provides headroom for moderate growth without immediate enterprise commitments. Enterprise customers can tailor limits to their specific traffic patterns, avoiding queueing or rejections during traffic spikes. Understanding these limits helps plan architecture and determine when to upgrade plans or negotiate custom Enterprise limits.

---