---
id: 2026-1106-lambda-clusters-b200-1-click-precios
type: pricing-claim
certainty: high
sources: [sources/2026-11-06-lambda-pricing.md]
links: ["[[2026-1101-lambda-1-click-clusters-minimo-16-gpus-y-escala-hasta-2000]]", "[[2026-1105-lambda-los-precios-de-cluster-no-suben-y-el-sobreprecio-frente-a-la-instancia-se-reduce]]"]
---
## Claim
NVIDIA HGX B200 1-Click Clusters have three volume-tiered pricing tiers: 16 GPUs at $9.86/GPU/hr (2 weeks–1 year), 64 GPUs at $9.36/GPU/hr (2 weeks–1 year), and 256+ GPUs at $8.87/GPU/hr (2 weeks–1 year), with custom pricing required for 1-year+ terms.

## Why It Matters
Price per GPU drops as cluster size grows: from $9.86 at 16 units to $8.87 at 256+, a 10.0 % reduction. This volume discount makes large-scale inference or training more economical than small starts, but the 1-year+ term requires a sales-team conversation rather than self-serve purchase.

[[2026-1101-lambda-1-click-clusters-minimo-16-gpus-y-escala-hasta-2000]] documents the minimum 16-GPU entry point and scale ceiling. [[2026-1105-lambda-los-precios-de-cluster-no-suben-y-el-sobreprecio-frente-a-la-instancia-se-reduce]] contrasts cluster per-GPU pricing against instance pricing: the B200 cluster 16-GPU tier at $9.86 carries a ~28 % premium over the 1x instance rate of $7.69/GPU/hr (the margin down from +47.4 % recorded on 2026-11-05, since only instance prices rose on 2026-11-16). The qualitative conclusion — cluster is more expensive than self-serve instance — remains unchanged.