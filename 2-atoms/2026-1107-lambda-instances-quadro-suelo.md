---
id: 2026-1107-lambda-instances-quadro-suelo
type: atom
certainty: solid
sources: [sources/2026-11-07-lambda-gpu-pricing.md]
links: ["[[2026-1105-lambda-el-alza-no-alcanza-a-las-filas-de-consumo-de-menos-de-2-29]]", "[[2026-1101-lambda-instancias-1x-precios-de-gpu-de-consumo]]"]
---

## Claim
La tabla de Instances de NVIDIA Quadro RTX 6000 de 24 GB VRAM capturada el 2026-11-07 muestra 14 vCPUs, 46 GiB de RAM, 512 GiB de SSD y un precio de $0.69/GPU/hr, con el pie "Plus applicable sales tax/VAT/GST". Al igual que el V100, el pie de tabla no incluye mención a la fecha de vigencia del 16 de noviembre, confirmando que este es el precio de suelo inmutable del catálogo.

## Why It Matters
Este átomo fija el precio de entrada más bajo del catálogo Lambda: Quadro RTX 6000 a $0.69/GPU/hr. A diferencia de las filas de H100/B200/A100 que anuncian cambios para el 16-Nov-2026, esta fila de "consumo/legacy" se mantiene sin cambios programados. Para el vault, este dato es esencial como ancla de precio: cualquier análisis de rentabilidad de GPU cloud debe comenzar de este suelo de $0.69/GPU/hr antes de considerar GPUs más rápidas pero más caras cuyas tarifas sí cambian el 16-Nov.

## [FRICTION]
> Ninguna fricción: este átomo del 11-07 es totalmente consistente con [[2026-1105-lambda-el-alza-no-alcanza-a-las-filas-de-consumo-de-menos-de-2-29.md]] y con el átomo 2026-1101-lambda-instancias-1x-precios-de-gpu-de-consumo.md. La captura confirma que las filas de "consumo barato" no tienen fecha de vigencia en el pie de tabla, a diferencia de las filas de gama alta. Esto valida la regla operativa del vault de categorizar filas por: (1) GPUs de datacenter (H100, B200, A100) con cambio de precio el 16-Nov-2026, y (2) GPUs de consumo/legacy (V100, Quadro RTX 6000, A6000, A10) con precios estables sin fecha de vigencia.