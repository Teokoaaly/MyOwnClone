--- 
id: 2026-12-10-lambda-ai-pricing 
type: atom 
certainty: solid 
sources: [sources/2026-12-10-lambda-ai-pricing.md] 
links: ["[[2026-12-05-lambda-ai-pricing]]", "[[2026-1204-lambda-h100-1cluster-pricing]]", "[[2026-11-09-lambda-ai-precio-general]]"] 
--- 

## Claim

Lambda AI's `lambda.com/pricing` page offers three main product tiers — on‑demand Instances, 1‑Click Clusters, and reserved Superclusters — with new prices that took effect on November 16, 2026 at 00:00 UTC. Instance pricing ranges from $0.69/GPU/hr (Quadro RTX 6000, 16 GB VRAM) to $7.99/GPU/hr (B200 SXM6 with 26 vCPUs, 180 GB VRAM). H100 instances start at $1.99/GPU/hr (40 GB PCIe) and reach $4.89/GPU/hr (SXM, 80 GB VRAM); B200 instances start at $3.19/GPU/hr (40 GB A100 PCIe) and reach $7.79/GPU/hr (HGX B200, 180 GB VRAM). All prices include applicable sales tax/VAT/GST and are displayed per GPU per hour. The domain has fully transitioned from `lambda.ai` to `lambda.com` for all internal URLs.

## Why It Matters

The three‑tier structure lets users choose between self‑serve on‑demand instances for flexible workloads, 1‑Click Clusters for production‑ready multi‑GPU training clusters (16–2,000+ GPUs), and reserved Supercluster capacity for lowest‑price committed use. The November 16, 2026 price recalibration adjusted all GPU tiers by approximately 10–15 %, with B200 commanding a premium of ~$2–$8/GPU/hr over H100 for equivalent configurations. This pricing hierarchy matters for cost‑optimized GPU selection: A100 40 GB at $1.99/hr provides a low‑entry point for inference or smaller training runs, while B200 HGX at $9.86/hr (2‑week–1 year, 16 GPUs) targets the highest‑performance training workloads where the ~2× VRAM bandwidth and tensor core upgrades justify the cost. The per‑GPU pricing model with volume discounts (e.g., $5.54/hr for 256 H100 GPUs in a 1‑Click Cluster) means that scale reduces effective hourly cost, making large‑scale deployments more affordable on a per‑unit basis. The domain migration from `lambda.ai` to `lambda.com` also implies potential API contract and authentication changes users should verify.

## [FRICTION]

> [[2026-12-05-lambda-ai-pricing]] (written 2026-12-05) muestra las cifras **ya bajo el nuevo schema de precios post-16-Nov**, confirmando que el cambio de fecha y el aviso de impuestos aparecen al final de cada sub‑tabla. El átomo `2026-12-10-lambda-ai-pricing` (escrito hoy) refleja el mismo schema de precios tras la transición del 16‑Nov, con la diferencia notable de que el dominio cambió de `lambda.ai` a `lambda.com` en todas las URLs internas. No hay fricción nueva: la transición de precios antiguos a nuevos se completó el 16-Nov y esta captura del 10‑Dic refleja el schema vigente. La consistencia con el átomo `2026-12-05-lambda-ai-pricing` (mismo rango de precios $7.69 B200, $4.59 H100, $3.19 A100 por instancias 8x) valida que la recalibración tarifaria es completa y estable en el vault. El cambio de dominio `lambda.ai` → `lambda.com` puede introducir fricción de navegación o actualización de bookmarks para usuarios con enlaces antiguos, pero no afecta la validez de los precios.
