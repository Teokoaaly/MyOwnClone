---
id: 2026-12-20-cloudflare-r2-worker-ai
type: atom
certainty: solid
sources: [sources/2026-12-20-cloudflare-r2-egress-free-object-storage-4.md]
links: ["[[2026-12-08-r2-ia-datasets]]", "[[2026-10-29-workers-ai]]"]
---

## Claim
R2 is integrated with Workers AI for on-edge model inference.

## Why It Matters
Combining R2 storage with Workers AI enables AI pipelines to keep data on the Cloudflare network without egress costs, allowing models to infer directly on stored datasets. This vertical integration reduces latency and eliminates data transfer costs for edge AI workloads.

## Links
- [[2026-12-08-r2-ia-datasets]]: Documents R2 as ideal for AI datasets; this atom extends that belief with the Workers AI integration capability.
- [[2026-10-29-workers-ai]]: Documents Workers AI pricing and edge inference capability; the link establishes the integration point.