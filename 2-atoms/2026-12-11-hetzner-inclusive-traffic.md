---
id: 2026-12-11-hetzner-inclusive-traffic
type: atom
certainty: solid
sources: [sources/2026-12-11-hetzner-cloud.md]
links: ["[[2026-1023-hetzner-cpx02-1-vcpu-5-99-al-mes]]", "[[2026-1023-hetzner-costes-por-categoria-vs-infraestructura-propia]]"]
---

## Claim

Los planes de Hetzner Cloud incluyen **20 TB de tráfico inclusive** mensual con la configuración por defecto, y el tráfico adicional tiene un coste de €0,00 por GB en el bloque de planes mostrado.

## Why It Matters

Having 20 TB inclusive traffic eliminates the per-GB surprise charges that make hyperscalers expensive for data-intensive workloads. The vault's reference CPX02 plan (€5,99/mes) bundles this traffic at no extra cost, making it verifiable infrastructure cost that can be counted on for budgeting unlike AWS's ~€1,560/mo or Azure's ~€1,287/mo for comparable traffic volumes.

## [FRICTION]

> [[2026-1023-hetzner-costes-por-categoria-vs-infraestructura-propia]] (escrita hace ~14 semanas) categoriza el hosting como `categoryPlatformOps` sin desglose de infraestructura, mientras que este átomo afirma que el tráfico de 20 TB está incluído en el precio base del plan compartido. Ambas pueden ser ciertas en distintos niveles de abstracción: la categorización de costes por categoría de tenant no necesariamente incluye o excluye el ancho de banda del plan base. Sin embargo, la afirmación de tráfico inclusive en el bloque de planes no aparece reflejada en el corte por categorías documentado, lo que crea una brecha de visibilidad que requiere juicio humano para resolver si el tráfico forma parte del coste fijo categorial o es un addendum separado.
