---
id: 2026-1201-lambda-instancias-v100
type: atom
certainty: solid
sources: [sources/2026-12-01-lambda-ai-pricing.md]
links: ["[[2026-1101-lambda-instancias-1x-precios-de-gpu-de-consumo]]", "[[2026-1105-lambda-los-precios-de-instances-suben-entre-13-y-15-por-ciento-no-un-dolar-uniforme]]"]
---

## Claim
Una instancia Tesla V100 de Lambda AI cuesta $0.79/GPU/hr con 16 GB de VRAM, 88 vCPUs, 448 GiB de RAM y 5.8 TiB de SSD; es la opción de entrada más barata del catálogo de Instances on-demand y la única generación anterior en la tabla actual.

## Why It Matters
A $0.79/GPU/hr, la V100 cuesta aproximadamente el 67.7% que una A100 40 GB a $1.99/GPU/hr, y representa el ~3.9% del costo de una H100 SXM individual a $4.59/GPU/hr; para presupuestos ajustados o cargas de trabajo que no requieren VRAM alta, la V100 es la única opción under $1/GPU/hr en el catálogo actual.

## [FRICTION]
No hay fricción detectada: el precio $0.79/GPU/hr se mantuvo unchanged entre capturas, a diferencia de las filas de gama alta (B200, H100, A100) que aumentaron ~15% en la actualización del 16 de noviembre de 2026 documentada en el átomo `2026-1105-lambda-los-precios-de-instances-suben-entre-13-y-15-por-ciento-no-un-dolar-uniforme`.
