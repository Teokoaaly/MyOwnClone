---
id: 2026-11-30-r2-migracion-progresiva-mc
type: atom
certainty: solid
sources: [sources/2026-11-30-cloudflare-r2-pricing.md]
links: ["[[2026-11-30-r2-sin-egress-mc]]", "\"[[2026-11-30-r2-api-s3-compatible-mc]]\""]
---

## Claim
R2 supports progressive migration: configure R2 to pull objects from your existing object storage provider as they are requested, allowing you to switch to R2 without managing large-scale data migration upfront.

## Why It Matters
Teams can adopt R2 incrementally, starting with new writes and progressively migrating read workloads. This eliminates the risk and complexity of large-scale data transfer projects, allowing organizations to benefit from zero-egress fees immediately while maintaining continuity with existing storage.

---