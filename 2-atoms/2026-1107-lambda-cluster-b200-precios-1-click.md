---
id: 2026-1107-lambda-cluster-b200-precios-1-click
type: atom
certainty: solid
sources: [sources/2026-11-07-lambda-gpu-pricing.md]
links: ["[[2026-1101-lambda-1-click-clusters-minimo-16-gpus-y-escala-hasta-2000]]", "[[2026-1106-lambda-clusters-b200-1-click-precios]]"]
---

## Claim
Las 1-Click Clusters de NVIDIA HGX B200 capturadas el 2026-11-07 tienen precios escalonados: $9.86/GPU/hr para 16 GPUs (2 semanas–1 año), $9.36/GPU/hr para 64 GPUs y $8.87/GPU/hr para 256+ GPUs (2 semanas–1 año), con la nota "* plus applicable sales tax/VAT/GST" en el pie de tabla, sin fecha de vigencia.

## Why It Matters
Este átomo fija los precios públicos de las clusters B200 visibles en la captura del 11-07, que siguen sin fecha de vigencia a diferencia de las tablas de Instances. Para el vault, esto refuerza la regla operativa de que los precios de clusters se citan "tal como aparecen" sin fechar la vigencia del 16 de noviembre, mientras que los instances sí tienen esa fecha. La escala de 16→64→256+ GPUs muestra la política de precios por volumen del proveedor para la línea premium.

## [FRICTION]
> [[2026-1104-lambda-la-nota-de-precios-nuevos-no-aparece-en-las-tablas-de-clusters.md]] (escrita ~3 días atrás) sostiene que las clusters no anuncian fecha de vigencia. Este átomo del 11-07 confirma la lectura: el pie es "* plus applicable sales tax/VAT/GST" sin mención al 16-Nov. Sin embargo, [[2026-1106-lambda-precio-efectivo-16-nov-2026.md]] afirma que los cambios de precio tienen "legal effect on November 16, 2026 at 00:00 UTC, as stated in the captured page footer". La tensión radica en si la ausencia de fecha en clusters significa que no hay cambio programado, o si el cambio afecta solo a Instances y los clusters mantienen precios previos.