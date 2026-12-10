---
id: 2026-1207-lambda-ai-instances-a100-40gb
type: atom
certainty: solid
sources: [sources/2026-12-07-lambda-ai-pricing.md]
links: ["[[2026-1107-lambda-instances-a100-80gb]]", "[[2026-1204-lambda-b200-instances-pricing]]"]
---

## Claim

Las instancias de NVIDIA A100 con 40 GB VRAM de Lambda AI están precio en $1.99/GPU/hr con 124 vCPUs, 1800 GiB RAM y 5.8 TiB SSD. Esta es la configuración de menor VRAM para A100 en la tabla de instancias, capturada el 7 de diciembre de 2026.

## Why It Matters

A $1.99/GPU/hr el A100 40 GB sirve como punto de entrada accesible a la familia A100, situado justo encima del piso V100 a $0.79/GPU/hr. El átomo `2026-1107-lambda-instances-a100-80gb` documenta el A100 80 GB a $3.19/GPU/hr, por lo que la variante de 40 GB a $1.99/GPU/hr ofrece un ~38% de ahorro frente al modelo de 80 GB, manteniendo el mismo factor de forma y capacidades de tensor cores, lo que la hace adecuada para cargas de trabajo de inferencia o entrenamiento más pequeño que no requieren los 80 GB de VRAM.

---