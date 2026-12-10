---
id: 2026-12-08-backblaze-b2-almacenamiento-tiers
type: atom
certainty: solid
sources: [sources/2026-12-08-backblaze-cloud-storage-pricing.md]
links: ["[[2026-12-08-backblaze-b2-overdrive]]", "[[2026-12-08-backblaze-b2-precio-base]]"]
---

## Claim

Backblaze B2 organiza sus precios en categorías de necesidad de almacenamiento: **Under 20TB**, **20TB - 50TB**, **50TB - 250TB**, **250TB - 1PB**, **1PB - 20PB**, **Over 20PB**. El precio base de $6.95/TB/mo se aplica dentro de cada categoría, con descuentos disponibles con volumen y compromisos de término.

## Why It Matters

Las categorías de necesidad de almacenamiento permiten a los clientes estimar costes según su escala de datos: un usuario con 30 TB paga una tarifa distinta a uno con 200 TB, aunque la unidad base ($6.95/TB/mo) se mantenga. Los descuentos por volumen y compromisos de término hacen que la escala mayor sea más económica por GB, incentivando la consolidación de datos. Para el vault, esto significa que proyectos que van desde pequeños prototipos (Under 20TB) hasta cargas de trabajo empresariales (1PB - 20PB) pueden ser predeciblemente presupuestados usando la misma estructura de precios, solo que con applied discounts at scale. El calculador de estimaciones muestra un escenario de 100 GB de snapshots con 750 TB de egress mensual incluida, demostrando cómo las categorías se traducen en costes reales.

## [FRICTION]

> [[2026-1103-backblaze-b2-arquetipos-de-carga-y-churn]] arquetipa los patrones de carga en Backup & DR, Active archive y Application storage, sugiriendo que diferentes categorías de almacenamiento tienen diferentes patronos de uso y churn. B2's tiered pricing **no contradice** ese arquetipo — los diferentes tiers (Under 20TB vs 1PB - 20PB) correlacionan naturalmente con diferentes casos de uso: los tiers más pequeños tienden a ser más orientados a desarrollo, testing y casos de uso individuales, mientras que los tiers empresariales correlacionan con workloads de producción, backup y archival a escala. Ambas pueden ser ciertas: la estructura de tiers es una categorización de escala, y el arquetipo de carga describe los patronos de uso dentro de cada escala. No hay contradicción directa, pero la correlación entre tier y caso de uso es informativa para la planificación. No auto-resuelto.

## 2026-12-08 — captura actualizada

La captura del 2026-12-08 **confirma la estructura de categorías** sin cambios: Under 20TB, 20TB - 50TB, 50TB - 250TB, 250TB - 1PB, 1PB - 20PB, Over 20PB siguen siendo las categorías de almacenamiento publicadas. El calculador de estimaciones para este capture muestra el escenario de 750 TB de egress mensual incluida y 53% de ahorro frente a AWS S3, re-validando el modelo de precios por escala.