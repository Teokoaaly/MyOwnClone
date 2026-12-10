---
id: 2026-1201-lambda-instancias-a100-40gb
type: atom
certainty: solid
sources: [sources/2026-12-01-lambda-ai-pricing.md]
links: ["[[2026-1101-lambda-instancias-1x-precios-de-gpu-de-consumo]]", "[[2026-1105-lambda-los-precios-de-instances-suben-entre-13-y-15-por-ciento-no-un-dolar-uniforme]]"]
---

## Claim
Una instancia NVIDIA HGX A100 con 40 GB de VRAM de Lambda AI cuesta $1.99/GPU/hr con 124 vCPUs, 1800 GiB de RAM y 5.8 TiB de SSD; es la configuración A100 de menor VRAM y precio más accesible de la tabla de Instances.

## Why It Matters
A $1.99/GPU/hr, la A100 de 40 GB es la entrada de gama media-alta: cuesta aproximadamente un 37.8% más que una A100 PCIe de 1x a $1.44/GPU/hr (no listada aquí pero de la tabla 1x), y sitúa a los usuarios con necesidades de VRAM moderada entre la opción A100 de 40 GB y la H100 SXM individual a $4.09/GPU/hr.

## [FRICTION]
No hay fricción detectada: el precio $1.99/GPU/hr es consistente con la captura del 2026-11-05 que ya documentó este tramo, y el átomo `2026-1105-lambda-los-precios-de-instances-suben-entre-13-y-15-por-ciento-no-un-dolar-uniforme` confirmó que este tramo también sufrió el aumento general del ~15% (de $1.79 a $1.99, +$0.20).
