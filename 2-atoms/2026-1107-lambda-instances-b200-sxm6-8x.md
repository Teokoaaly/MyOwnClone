---
id: 2026-1107-lambda-instances-b200-sxm6-8x
type: atom
certainty: solid
sources: [sources/2026-11-07-lambda-gpu-pricing.md]
links: ["[[2026-1101-lambda-instancias-1x-precios-de-gpu-de-consumo]]", "[[2026-1106-lambda-instances-hgx-b200-1x-precio-gpu-hr]]"]
---

## Claim
La tabla de Instances de NVIDIA HGX B200 SXM6 de 8 GPUs (configuración 8x) capturada el 2026-11-07 muestra 180 GB de VRAM, 208 vCPUs, 2900 GiB de RAM, 22 TiB de SSD y un precio de $7.69/GPU/hr, con el pie "Plus applicable sales tax/VAT/GST. These prices take effect November 16, 2026, at 00:00 UTC. Until then, log in to your Lambda Cloud account to see current pricing."

## Why It Matters
Este átomo captura la configuración 8x de B200 SXM6 tal como aparece en la última captura antes de la vigencia del 16-Nov-2026. El pie de tabla anuncia explícitamente que las cifras mostradas son las nuevas precios que entrarán en vigor el 16 de noviembre. Para el vault, esto sirve como punto de referencia: las tarifas de $7.69/GPU/hr son las que se cobrarán a partir del 16-Nov, no las vistas previamente (que eran $6.69/GPU/hr según la captura del 11-05). El cambio de $6.69 a $7.69 (+15.2%) es consistente con los incrementos observados en otras filas de gama alta.

## [FRICTION]
> [[2026-1105-lambda-el-pie-de-tabla-pasa-de-new-prices-a-these-prices.md]] documenta el cambio de palabra de "New prices" a "These prices" entre el 11-04 y el 11-05. Este átomo del 11-07 confirma que "These prices" es ahora la fórmula estándar en todas las tablas de Instances. La fricción con [[2026-1104-lambda-la-tabla-de-precios-nuevos-muestra-las-mismas-cifras-que-las-capturas-anteriores.md]] persiste: ese átomo sugería que las cifras de la tabla podían ser las nuevas ya en el 11-04, pero la mención explícita "These prices take effect November 16" en el 11-07 respalda la lectura de que la tabla muestra precios futuros, no precios actuales vigentes hasta el 16-Nov.