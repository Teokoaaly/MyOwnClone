---
id: 2026-1107-lambda-instances-v100-suelo
type: atom
certainty: solid
sources: [sources/2026-11-07-lambda-gpu-pricing.md]
links: ["[[2026-1105-lambda-el-alza-no-alcanza-a-las-filas-de-consumo-de-menos-de-2-29]]", "[[2026-1101-lambda-instancias-1x-precios-de-gpu-de-consumo]]"]
---

## Claim
La tabla de Instances de NVIDIA Tesla V100 de 16 GB VRAM capturada el 2026-11-07 muestra 88 vCPUs, 448 GiB de RAM, 5.8 TiB de SSD y un precio de $0.79/GPU/hr, con el pie "Plus applicable sales tax/VAT/GST". A diferencia de las filas de gama alta, el pie de tabla no incluye mención a fechas de vigencia del 16 de noviembre, confirmando que esta es la tarifa de suelo establecida y sin cambios programados.

## Why It Matters
Este átomo documenta el precio de referencia más bajo en la captura del 11-07: el V100 a $0.79/GPU/hr sigue intacto, a diferencia de las filas de B200, H100 y A100 que anunciaban cambios para el 16-Nov-2026. Para el vault, esto reafirma la regla de que las filas de "consumo barato" (V100, Quadro RTX 6000, A6000, A10) no forman parte del cambio de precio programado, mientras que las GPUs de datacenter (H100, B200, A100) sí tienen la vigencia del 16 de noviembre. Este dato es base para cualquier comparación de costos que implique inferencia local vs. cloud GPU.

## [FRICTION]
> Ninguna fricción: este átomo del 11-07 es consistente con [[2026-1105-lambda-el-alza-no-alcanza-a-las-filas-de-consumo-de-menos-de-2-29.md]] que establece que las filas baratas ($0.79 V100, $0.69 Quadro RTX 6000, $1.09 A6000, $1.29 A10, $1.99 A100 40 GB) se mantienen sin cambios. La captura del 11-07 confirma la estabilidad de la fila V100 y respalda la clasificación del vault entre "GPU de datacenter con precio que cambia el 16-Nov" y "GPU de consumo con precios estables".