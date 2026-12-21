---
id: 2026-12-11-hetzner-traffic-cost-advantage
type: atom
certainty: solid
sources: [sources/2026-12-11-hetzner-cloud.md]
links: ["[[2026-1023-hetzner-cpx02-1-vcpu-5-99-al-mes]]", "[[2026-1023-hetzner-costes-por-categoria-vs-infraestructura-propia]]"]
---

## Claim

El comparador de costes de tráfico de Hetzner Cloud muestra unahorroro de €7,833/mes frente a AWS (€1,560,28), Azure (€1,287,00) y Google (€1,326,50), ofreciendo Hetzner el tráfico por **€0,00/mes** con 20 TB inclusive.

## Why It Matters

El apartado de "Data traffic in price comparison" evidencia que el modelo de incluír 20 TB de tráfico y cobrar €0,00 por adicional contrasta radicalmente con los modelos de egress de los hyperscalers, donde el tráfico adicional puede multiplicar el coste total por 3-4×. Para workloads con tráfico sostenido, esto convierte a Hetzner en la opción económicamente viable frente a proveedores que cobran primas de egress, permitiendo al vault reallocar presupuesto de infraestructura a capas de servicio en lugar de transferencia de datos.

## [FRICTION]

> [[2026-1023-hetzner-costes-por-categoria-vs-infraestructura-propia]] (escrita hace ~14 semanas) documenta el coste de infraestructura por categoría de tenant pero no incluye el renglón de egress de datos como categoría propia, mientras que este átomo trata exclusivamente del comparativo de costes de tráfico entre proveedores. Ambas afirmaciones son compatibles: la categorización de costes por eje de tenant puede omite el egress mientras que el comparativo de precios aborda específicamente ese rubro. No hay contradicción directa, pero la omisión del egress en el corte categorial significa que el ahorro total de infraestructura del vault queda subreportado si solo se miran las categorías documentadas, lo que requiere juicio humano para contabilizar el full cost of ownership.
