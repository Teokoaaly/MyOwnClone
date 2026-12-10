---
id: 2026-1204-lambda-a100-instance-pricing
type: atom
certainty: solid
sources: [sources/2026-12-04-lambda-ai-pricing.md]
links: ["[[2026-1204-lambda-b200-1cluster-pricing]]", "[[2026-1104-lambda-a100-instances-precio-por-gpu-hr]]"]
---

## Claim
Las instancias de Lambda con HGX A100 ofrecen 5 configuraciones de VRAM: 80GB a $3.19/GPU/hr (240 vCPUs, 1800GiB RAM, 19.5TiB SSD) y 40GB a $1.99/GPU/hr (124/60/30 vCPUs, 1800GiB RAM con 5.8/1.0/512GiB SSD respectivamente); también hay A10 (24GB) a $1.29/GPU/hr y A6000 (48GB) a $0.69-$1.09/GPU/hr dependiendo de vCPUs.

## Why It Matters
A100 a $1.99/GPU/hr representa una reducción del 67% frente a H100 ($6.16) y del 35% frente a B200 ($3.19), convirtiéndolo en la opción de costo-efectivo para cargas de trabajo que no requieren los 80GB de H100 ni los 180GB de B200. El modelo A10 a $1.29/GPU/hr extiende acceso a cargas más ligeras, mientras que A6000 a $0.69-$1.09/GPU/hr cubre casos de uso de HPC y inferencia básica.

## [FRICTION]
La proliferación de 5 configuraciones de A100 (dos de 40GB y tres de 80GB) con precios que se superponen ($1.99 para ambas de 40GB y $3.19 para las de 80GB) puede crear confusión sobre qué configuración elegir para una carga de trabajo dada — la diferencia de VRAM (40GB vs 80GB) justifica el precio doble, pero no está siempre clara la frontera de usabilidad.