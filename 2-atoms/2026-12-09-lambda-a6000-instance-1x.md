---
id: 2026-12-09-lambda-a6000-instance-1x
type: atom
certainty: solid
sources: [sources/2026-12-09-pricing.md]
links: ["[[2026-12-09-lambda-tax-note]]", "[[2026-12-09-lambda-v100-instance-1x]]"]
---
## Claim
Lambda offers NVIDIA A6000 1-GPU instances at $1.09/GPU/hr with 48 GB VRAM, 56 vCPUs, 400 GiB RAM, and 1 TiB SSD, positioned as a mid-tier GPU option between V100 and A100.

## Why It Matters
The A6000 at $1.09/GPU/hr sits between the V100 at $0.79/GPU/hr (38% premium) and the A100 40 GB at $1.99/GPU/hr (82% premium). The 48 GB VRAM capacity enables models with ~10B parameters in full precision, offering a meaningful step up from V100's 16 GB while costing ~45% less than the cheapest A100 40 GB option. The $1.09/hr rate translates to ~$790/month per GPU at 24/7 operation, positioning the A6000 as a cost-effective choice for workloads that need more VRAM than V100 provides but don't require the Tensor Core advantages or larger memory capacity of A100. For many inference and fine-tuning workloads, the A6000 offers the best price-to-VRAM ratio on Lambda's platform.

---