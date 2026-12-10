---
id: 2026-1106-lambda-clusters-h100-1-click-precios
type: pricing-claim
certainty: high
sources: [sources/2026-11-06-lambda-pricing.md]
links: ["[[2026-1101-lambda-1-click-clusters-minimo-16-gpus-y-escala-hasta-2000]]", "[[2026-1105-lambda-los-precios-de-cluster-no-suben-y-el-sobreprecio-frente-a-la-instancia-se-reduce]]"]
---
## Claim
NVIDIA HGX H100 1-Click Clusters have three volume-tiered pricing tiers: 16 GPUs at $6.16/GPU/hr (2 weeks–1 year), 64 GPUs at $5.85/GPU/hr (2 weeks–1 year), and 256 GPUs at $5.54/GPU/hr (2 weeks–1 year), with custom pricing required for 1-year+ terms.

## Why It Matters
Price per GPU drops from $6.16 at 16 units to $5.54 at 256+, a 10.1 % reduction mirroring the B200 tier structure. This volume discount makes H100 clusters competitive against on-demand instances, but the 1-year+ term again requires direct contact.

[[2026-1101-lambda-1-click-clusters-minimo-16-gpus-y-escala-hasta-2000]] documents the minimum 16-GPU entry point and scale ceiling. [[2026-1105-lambda-los-precios-de-cluster-no-suben-y-el-sobreprecio-frente-a-la-instancia-se-reduce]] contrasts cluster per-GPU pricing against instance pricing: the H100 cluster 16-GPU tier at $6.16 carries a ~34 % premium over the 1x instance rate of $4.59/GPU/hr (the margin down from +54.4 % recorded on 2026-11-05, since only instance prices rose on 2026-11-16). The qualitative conclusion — cluster is more expensive than self-serve instance — remains unchanged.