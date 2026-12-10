---
id: 2026-12-09-lambda-v100-instance-1x
type: atom
certainty: solid
sources: [sources/2026-12-09-pricing.md]
links: ["[[2026-12-02-lambda-hgx-h100-pricing]]", "[[2026-1105-lambda-los-precios-de-instances-suben-entre-13-y-15-por-ciento-no-un-dolar-uniforme]]"]
---
## Claim
Lambda offers Tesla V100 1-GPU instances at $0.79/GPU/hr with 16 GB VRAM, 88 vCPUs, 448 GiB RAM, and 5.8 TiB SSD, the most affordable GPU option on the platform.

## Why It Matters
The V100 1x at $0.79/GPU/hr is Lambda's entry-level GPU offering, priced at less than 1/5th of the cheapest A100 40 GB at $1.99/GPU/hr. The 16 GB VRAM capacity limits model sizes to ~3B parameters in full precision, making V100 suitable for smaller training runs, inference, and development workloads. At $0.79/hr, this translates to ~$570/month per GPU at 24/7 operation, representing the lowest-cost GPU option on Lambda for workloads that can operate within V100 memory constraints. The V100 instances remain viable for many AI workloads where the 16 GB VRAM is sufficient and the ~4-8x cost savings versus A100/H100 are justified.

---