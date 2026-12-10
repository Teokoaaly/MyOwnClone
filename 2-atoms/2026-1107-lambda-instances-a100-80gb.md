---
id: 2026-1107-lambda-instances-a100-80gb
type: atom
certainty: solid
sources: [sources/2026-11-07-lambda-gpu-pricing.md]
links: ["[[2026-1101-lambda-instancias-1x-precios-de-gpu-de-consumo]]", "[[2026-1106-lambda-instances-hgx-a100-80gb-precio-gpu-hr]]"]
---

## Claim
La tabla de Instances de NVIDIA HGX A100 de 80 GB VRAM (configuración 8x) capturada el 2026-11-07 muestra 240 vCPUs, 1800 GiB de RAM, 19.5 TiB de SSD y un precio de $3.19/GPU/hr, con el pie "Plus applicable sales tax/VAT/GST. These prices take effect November 16, 2026, at 00:00 UTC. Until then, log in to your Lambda Cloud account to see current pricing."

## Why It Matters
Este átomo captura la configuración A100 de 80 GB de la tabla de Instances en la captura del 11-07. El pie de tabla confirma que $3.19/GPU/hr son "These prices" con vigencia el 16-Nov-2026. Esta cifra coincide con el átomo existente [[2026-1106-lambda-instances-hgx-a100-80gb-precio-gpu-hr.md]], lo que valida que los precios mostrados en el 11-07 son efectivamente los nuevos precios anunciados, no los anteriores ($2.79 en la captura del 11-05 previa al cambio). La consistencia entre el 11-07 y el 11-06-atomo validado da confianza al vault en citar estas tarifas como las nuevas tarifas vigentes desde el 16-Nov.

## [FRICTION]
> [[2026-1105-lambda-el-pie-de-tabla-pasa-de-new-prices-a-these-prices.md]] documentó el cambio de palabra en la captura intermedia del 11-05. Este átomo del 11-07 cierra el ciclo: la etiqueta "These prices" está estable y las cifras de la tabla ($3.19) coinciden con las del átomo 11-06, confirmando que el 11-07 muestra los nuevos precios efectivos. Se resuelve la fricción a favor de la lectura de que el 11-04 anunciaba cambio, el 11-05 mostró las nuevas cifras con la nueva etiqueta, y el 11-07 confirma que esas cifras son las que entrarán en vigor el 16-Nov-2026.