---
id: 2026-1107-lambda-instances-gh200
type: atom
certainty: solid
sources: [sources/2026-11-07-lambda-gpu-pricing.md]
links: ["[[2026-1105-lambda-el-gh200-sube-a-2-59-y-se-aleja-del-h100-pcie]]", "[[2026-1101-lambda-instancias-1x-precios-de-gpu-de-consumo]]"]
---

## Claim
La tabla de Instances de NVIDIA GH200 capturada el 2026-11-07 muestra 96 GB de VRAM, 64 vCPUs, 432 GiB de RAM y 4 TiB de SSD con un precio de $2.59/GPU/hr, con el pie "Plus applicable sales tax/VAT/GST. These prices take effect November 16, 2026, at 00:00 UTC. Until then, log in to your Lambda Cloud account to see current pricing."

## Why It Matters
Este átomo captura el GH200 en la última captura antes de la vigencia del 16-Nov-2026. El GH200 ocupa un posición intermedia en la estructura de precios: más barato que H100 ($4.59/GPU/hr en 8x SXM) pero más caro que A100 40GB ($1.99/GPU/hr). El pie de tabla etiqueta $2.59/GPU/hr como "These prices" con vigencia el 16-Nov-2026, confirmando que el aumento de $2.29 a $2.59 observado en la captura del 11-05 ya forma parte de los nuevos precios establecidos. La distancia frente al H100 PCIe crece de $1.00 ($3.29−$2.29) a $1.20 ($3.79−$2.59), lo que este átomo documenta como parte del patrón de reestructuración de la banda de precios.

## [FRICTION]
> [[2026-1105-lambda-el-gh200-sube-a-2-59-y-se-aleja-del-h100-pcie.md]] documenta el aumento de $2.29 a $2.59 en la captura del 11-05. Este átomo del 11-07 cierra el ciclo: el precio de $2.59 es consistente con el átomo 11-06 [[2026-1106-lambda-instances-hgx-b200-1x-precio-gpu-hr.md]] y con la etiqueta "These prices" en la captura del 11-07. No hay contradicción: el GH200 a $2.59 es un nuevo precio vigente desde el 16-Nov-2026, desplazando al GH200 anterior de $2.29. El vault puede citar este átomo como dato de la evolución de precio del GH200 en la transición al nuevo régimen de precios.