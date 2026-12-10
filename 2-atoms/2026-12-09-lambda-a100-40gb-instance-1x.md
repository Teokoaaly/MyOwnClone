---
id: 2026-12-09-lambda-a100-40gb-instance-1x
type: atom
certainty: solid
sources: [sources/2026-12-09-pricing.md]
links: ["[[2026-12-02-lambda-hgx-h100-pricing]]", "[[2026-1105-lambda-los-precios-de-instances-suben-entre-13-y-15-por-ciento-no-un-dolar-uniforme]]"]
---
## Claim
Lambda offers HGX A100 40 GB 1-GPU instances at $1.99/GPU/hr with 124 vCPUs, 1800 GiB RAM, and 5.8 TiB SSD, the most cost-effective A100 option on the platform.

## Why It Matters
The A100 40 GB 1x at $1.99/GPU/hr undercuts the A100 80 GB 1x at $2.79/GPU/hr by 40%, making it the entry-level A100 option for workloads that don't require 80 GB VRAM. At this price point, the 40 GB VRAM limits model sizes to ~8B parameters in full precision, but remains competitive for inference and many training workloads. The $1.99/hr rate translates to ~$1,440/month per GPU at 24/7 operation, positioning this as the most affordable GPU option on Lambda that still delivers A100 architecture benefits (Tensor Cores, FP16/BF16 throughput). For budget-constrained workloads, this is the lowest-cost entry into NVIDIA's current-generation architecture.

---