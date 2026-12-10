---
id: 2026-1207-lambda-ai-instances-h100-sxm-8x
type: atom
certainty: solid
sources: [sources/2026-12-07-lambda-ai-pricing.md]
links: ["[[2026-1204-lambda-b200-instances-pricing]]", "[[2026-1107-lambda-instances-h100-sxm-8x]]"]
---

## Claim

Las instancias de NVIDIA HGX H100 con 80 GB VRAM de Lambda AI están precio en $4.59/GPU/hr con 208 vCPUs, 1800 GiB RAM y 22 TiB SSD, correspondiente a la configuración 8x (8 GPUs por instancia). Esta configuración equilibra rendimiento y precio en la tabla de instancias, capturada el 7 de diciembre de 2026.

## Why It Matters

A $4.59/GPU/hr la configuración H100 8x sitúa al precio aproximadamente un 68% por encima del piso V100 a $0.79/GPU/hr y aproximadamente un 40% por debajo de la configuración B200 8x a $7.69/GPU/hr. El equilibrio de 80 GB VRAM, 208 vCPUs y 1800 GiB RAM lo hace ideal para la mayoría de cargas de trabajo de entrenamiento y inferencia de modelos grandes, ofreciendo un 80% más de VRAM que el A100 40 GB a $1.99/GPU/hr, pero a un 57% de costo. El átomo `2026-1106-lambda-instances-hgx-h100-1x-precio-gpu-hr` documenta que a $4.59/GPU/hr el H100 1x instance sits between the V100 floor at $0.79 and the A100 40 GB at $1.99, y la captura del 12-07 confirma que este rango multi-configuración es consistente en la tabla completa.

---