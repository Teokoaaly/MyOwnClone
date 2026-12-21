---
id: 2026-12-20-cloudflare-r2-sin-egressos
type: atom
certainty: solid
sources: [sources/2026-12-20-cloudflare-r2-egress-free-object-storage-4.md]
links: ["[[2026-1109-r2-sin-coste-de-egress]]", "[[2026-1031-r2-egress-cero-contrasta-con-egress-de-workers]]"]
---

## Claim
R2 has no egress fees — data transfer out of object storage is free.

## Why It Matters
Eliminating egress costs changes the economic calculus for workloads that transfer data frequently, such as AI training pipelines, CDN-backed storage, and multi-cloud data portability. This is a key differentiator versus S3 and even versus B2's 3x free egress threshold.

## Links
- [[2026-1109-r2-sin-coste-de-egress]]: Earlier capture confirming R2's zero-egress policy.
- [[2026-1031-r2-egress-cero-contrasta-con-egress-de-workers]]: Compares R2's free egress against B2's 3x model and documented edge-case pricing.