---
id: 2026-11-30-r2-precios-infrequent-access-mc
type: atom
certainty: solid
sources: [sources/2026-11-30-cloudflare-r2-pricing.md]
links: ["[[2026-11-30-r2-sin-egress-mc]]", "\"[[2026-11-30-r2-escalado-cercano-a-infinito-mc]]\""]
---

## Claim
Infrequent Access Storage pricing: Paid tier is $0.01 per GB-month. Class A operations: $9.00 per million requests. Class B operations: $0.90 per million requests. Infrequent Access Data Retrieval: $0.01 per GB.

## Why It Matters
Workloads with less frequent access patterns can achieve lower storage costs than Standard tier, but retrieval incurs per-GB fees. Class B's higher free quota (vs Class A's minimal free tier) makes it suitable for backup and archival use cases where some read activity is expected.

---