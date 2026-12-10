---
id: 2026-12-09-lambda-gh200-instance-1x
type: atom
certainty: solid
sources: [sources/2026-12-09-pricing.md]
links: ["[[2026-12-02-lambda-hgx-h100-pricing]]", "[[2026-1105-lambda-los-precios-de-instances-suben-entre-13-y-15-por-ciento-no-un-dolar-uniforme]]"]
---
## Claim
Lambda offers NVIDIA GH200 1-GPU instances at $2.29/GPU/hr with 96 GB VRAM (combined H100 + Grace CPU), 64 vCPUs, 432 GiB RAM, and 4 TiB SSD, bridging the gap between H100 and A100 offerings.

## Why It Matters
The GH200 at $2.29/GPU/hr occupies a unique price tier between the A100 40 GB at $1.99/GPU/hr and the A100 80 GB at $2.79/GPU/hr. The 96 GB unified VRAM (H100 + Grace CPU) significantly exceeds both A100 variants, enabling workloads that require large CPU-GPU coherent memory. At $2.29/hr (~$1,660/month at 24/7), the GH200 offers a middle ground: more VRAM than A100 40 GB for only 15% more per hour, but 18% less than A100 80 GB. The GH200 is particularly valuable for large language model inference where the Grace CPU can pre-process data while the H100 GPU processes, or for datasets that fit in the 96 GB unified memory but exceed A100 limits.

---