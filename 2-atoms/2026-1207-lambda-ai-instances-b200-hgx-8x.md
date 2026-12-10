---
id: 2026-1207-lambda-ai-instances-b200-hgx-8x
type: atom
certainty: solid
sources: [sources/2026-12-07-lambda-ai-pricing.md]
links: ["[[2026-1204-lambda-b200-instances-pricing]]", "[[2026-1107-lambda-instances-a100-80gb]]"]
---

## Claim

Las instancias de NVIDIA HGX B200 con 180 GB VRAM de Lambda AI están precio en $7.69/GPU/hr con 208 vCPUs, 2900 GiB RAM y 22 TiB SSD, correspondiente a la configuración 8x (8 GPUs por instancia). Esta es la configuración de mayor VRAM y rendimiento en la tabla de instancias, capturada el 7 de diciembre de 2026.

## Why It Matters

A $7.69/GPU/hr la configuración B200 8x representa el punto premium de la tabla de instancias, aproximadamente un 52% más cara que la configuración H100 8x a $4.59/GPU/hr y un 280% más cara que la configuración A100 80 GB a $3.19/GPU/hr. El amplio VRAM de 180 GB y el alto número de vCPUs (208) lo hacen adecuado para cargas de trabajo de entrenamiento de modelos muy grandes y memoria intensiva. El átomo `2026-1204-lambda-b200-instances-pricing` documenta el rango completo de precios B200 ($7.69-$7.99/GPU/hr), y la captura del 12-07 confirma que $7.69/GPU/hr es la entrada del rango para la configuración 8x de 180 GB VRAM.

---