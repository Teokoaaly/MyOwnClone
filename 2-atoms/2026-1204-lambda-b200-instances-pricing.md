---
id: 2026-1204-lambda-b200-instances-pricing
type: atom
certainty: solid
sources: [sources/2026-12-04-lambda-ai-pricing.md]
links: ["[[2026-1204-lambda-b200-1cluster-pricing]]", "[[2026-1104-lambda-b200-instances-precio-por-gpu-hr]]"]
---

## Claim
Las instancias de B200 de Lambda van desde $7.69/GPU/hr (180GB VRAM, 208 vCPUs, 2900GiB RAM, 22TiB SSD) hasta $7.99/GPU/hr (180GB VRAM, 26 vCPUs, 360GiB RAM, 2.75TiB SSD); H100 instancias van desde $3.79/GPU/hr (80GB, 26 vCPUs, 225GiB SSD, 1TiB) hasta $4.89/GPU/hr (80GB, 208 vCPUs, 1800GiB RAM, 22TiB); A100 desde $1.99/GPU/hr (40GB, 30 vCPUs, 220GiB SSD, 512GiB) hasta $3.19/GPU/hr (80GB, 240 vCPUs, 1800GiB RAM, 19.5TiB).

## Why It Matters
B200 instancias tienen un 68% de prima sobre H100 y un 280% de prima sobre A100 por GPU/hr, reflejando el salto de rendimiento de H100 a B200. El rango estrecho ($7.69-$7.99) sugiere una tarifa plana por configuración de VRAM con variaciones solo por vCPU/RAM/SSD, lo que simplifica la elección pero encarece el acceso en comparación con A100.

## [FRICTION]
El precio de B200 instancias es fijo por configuración de VRAM ($7.69-$7.99), lo que significa que no hay descuentos por volumen ni trigramas de precio basados en uso — a diferencia de los clusters 1-Click donde el precio por GPU/hr desciende de $9.86 a $8.87 al escalar de 16 a 256+ GPUs. Esto encarece las instancias B200 para cargas de trabajo prolongadas.