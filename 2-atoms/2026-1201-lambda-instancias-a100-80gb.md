---
id: 2026-1201-lambda-instancias-a100-80gb
type: atom
certainty: solid
sources: [sources/2026-12-01-lambda-ai-pricing.md]
links: ["[[2026-1101-lambda-instancias-1x-precios-de-gpu-de-consumo]]", "[[2026-1105-lambda-los-precios-de-instances-suben-entre-13-y-15-por-ciento-no-un-dolar-uniforme]]"]
---

## Claim
Una instancia NVIDIA HGX A100 con 80 GB de VRAM de Lambda AI cuesta $3.19/GPU/hr con 240 vCPUs, 1800 GiB de RAM y 19.5 TiB de SSD; es la configuración A100 de mayor VRAM y sits entre H100 8x ($4.59) y A100 40GB ($1.99) en la jerarquía de precios.

## Why It Matters
A $3.19/GPU/hr, la A100 de 80 GB cuesta ~$25.52/hora en total para 8 GPUs, o ~$11,650/mes a 24/7; el precio sitúa esta configuración a +14.3% respecto al tramo anterior de referencia (antes $2.79/GPU/hr según capturas previas), consistente con el aumento general del ~15% detectado a partir del 16 de noviembre de 2026.

## [FRICTION]
No hay fricción detectada: el precio $3.19/GPU/hr confirma el aumento documentado en el átomo `2026-1105-lambda-los-precios-de-instances-suben-entre-13-y-15-por-ciento-no-un-dolar-uniforme`, que registró el paso de $2.79 a $3.19/GPU/hr para A100 80 GB como parte del ajuste general del 15%.
