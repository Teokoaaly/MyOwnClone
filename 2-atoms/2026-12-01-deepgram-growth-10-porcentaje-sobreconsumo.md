---
id: 2026-12-01-deepgram-growth-10-porcentaje-sobreconsumo
type: atom
certainty: solid
sources: [sources/2026-12-01-deepgram-pricing.md]
links: ["[[2026-1107-deepgram-growth-plan]]", "[[2026-11-30-deepgram-concurrency-limits]]"]
---

## Claim

Deepgram Growth plan includes a 10% overage premium: exceeding your prepaid annual credits bills at Growth rate plus 10%, charged weekly on Mondays for the prior week. Without a card on file, requests return a 402 error. This creates friction because the advertised "up to 20% savings versus Pay as you go" can effectively approach Pay as you go costs if consumption consistently exceeds the $4,000/year commitment.

## Why It Matters

Users evaluating the Growth plan must account for the 10% overage premium when projecting total cost of ownership. For workloads with variable or intermittent consumption, the effective cost per minute can climb close to Pay as you go rates, undermining the value proposition of the 20% discount. The weekly billing cycle (Mondays for prior week) requires careful credit monitoring and maintaining a card on file to avoid service interruptions via 402 errors. This friction is especially relevant for applications with seasonal or spike-based usage patterns that may regularly exceed committed credits.

## [FRICTION]

> [[2026-1107-deepgram-growth-plan]] (written 2026-11-07) promotes Growth as offering "up to 20% savings versus Pay as you go billing," but does not explicitly surface the 10% overage premium that applies when credits are exceeded. The advertised savings assume consistent usage within the committed volume, while the 10% premium on overage can erode or eliminate those savings for variable consumption patterns. Both statements can be technically true — the 20% discount applies to base rates within credit limits, and the 10% premium applies only to overage — but for users whose usage patterns consistently exceed their commitment, the effective cost advantage disappears. This contradiction is marked for human judgment to determine whether the marketing claim should qualify the 20% savings with overage caveats.

---