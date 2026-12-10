---
id: 2026-12-05-hetzner-shared-vs-dedicado
type: atom
certainty: solid
sources: [sources/2026-12-05-hetzner-cloud.md]
links: ["[[2026-1023-hetzner-compartido-vs-dedicado-criterio-de-uso]]", "[[2026-1109-hetzner-cost-optimized-plan]]"]
---

## Claim

Hetzner Cloud diferencia entre **Shared** (recursos compartidos) y **Dedicated** (recursos dedicados) con criterios de uso distintos: los planes Shared son ideales para entornos de desarrollo y testing con patrones de uso variables, mientras que los planes Dedicated están diseñados para aplicaciones empresariales con cargas de trabajo de producción sostenidas.

## Why It Matters

Esta distinción ayuda a los usuarios a alinear el tipo de plan con el patrón de consumo real: elegir Shared evita pagar por recursos dedicados que no se utilizan, pero riesgo de cuellos de botella si la carga de trabajo se vuelve sostenida. Por el contrario, Dedicated garantiza performance predecible para cargas críticas pero a un costo significativamente mayor (el salto desde el plan compartido más barato hasta General Purpose dedicado comienza en €36.99/mes, un orden de magnitud más que la entrada compartida).

## [FRICTION]

> [[2026-1023-hetzner-escalera-de-precios-y-salto-a-dedicados]] registra que el salto a recursos dedicados en Hetzner implica +€37.00 (×6.70) frente al plan compartido, con General Purpose desde €43.49/mes. Este átomo y el presente comparten el claim de que el precio de previsibilidad ya no es el factor decisivo: pasa a ser el cumplimiento de requisitos de isolation y performance. No hay fricción directa entre ambos átomos, pero ambos refuerzan la misma creencia operativa sobre el costo de la previsibilidad.

---