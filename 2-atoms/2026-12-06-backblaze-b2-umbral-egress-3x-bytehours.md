---
id: 2026-12-06-backblaze-b2-umbral-egress-3x-bytehours
type: atom
certainty: solid
sources: [sources/2026-12-06-www-backblaze-com-ebbde3e7c8.md]
links: ["[[2026-11-30-backblaze-b2-precio-base]]", "[[2026-12-05-backblaze-b2-comparacion-costos]]"]
---

## Claim
All B2 Cloud Storage users get free egress up to 3x their average monthly storage, where the average is calculated over byte-hours during the billing cycle; egress beyond 3x is billed at $0.01/GB with no surprise fees or penalties.

## Why It Matters
The 3x threshold, based on monthly byte-hours rather than raw GB stored, creates a more forgiving model for workloads with predictable or moderate egress patterns. For workloads staying within 3x of average monthly storage, egress is entirely free. Sustained workloads exceeding this threshold incur a modest $0.01/GB overage, which can be mitigated by using partner CDNs (Fastly, Cloudflare, bunny.net, CacheFly, CoreWeave, Equinix Metal, Vultr, phoenixNAP) that provide unlimited free egress. This model balances predictability with flexibility, making B2 viable for both steady and bursty egress workloads.

## [FRICTION]
No friction with existing atoms. [[2026-12-05-backblaze-b2-comparacion-costos]] confirms the same 3x free egress model and threshold calculation, and [[2026-11-30-backblaze-b2-precio-base]] establishes the baseline pricing. This atom merely restates the mechanism (byte-hours calculation) without contradicting the cost implications or threshold values documented in those atoms. Both agree that egress beyond 3x costs $0.01/GB.