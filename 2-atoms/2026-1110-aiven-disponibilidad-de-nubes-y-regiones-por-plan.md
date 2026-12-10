---
id: 2026-1110-aiven-disponibilidad-de-nubes-y-regiones-por-plan
type: atom
certainty: solid
sources: [0-raw/archive/2026-11-10-aiven-pricing.md]
links: ["[[2026-1109-aiven-precio-todo-incluyente]]", "[[2026-1102-aiven-sla-99-99-solo-desde-el-plan-startup]]", "[[2026-1104-aiven-nueve-regiones-seleccionables-frente-al-claim-de-100-mas]]"]
---

## Claim

La disponibilidad de nubes y regiones en Aiven es dependiente del plan: los planes Free y Developer tienen disponibilidad limitada; Hobbyist soporta DigitalOcean, Google Cloud y OVH; los planes Startup, Business y Premium soportan AWS, DigitalOcean, Google Cloud, Microsoft Azure, OVH y UpCloud (6 nubes); el selector de regiones muestra 9 códigos regionales específicos, mientras que la FAQ de vendors de una sola tecnología afirma que Aiven opera "in 100+ regions" — la diferencia es que las 9 son regiones seleccionables por el usuario y 100+ es cobertura global de marketing.

## Why It Matters

Para el vault, que compara proveedores en una sola región europea, lo relevante no es la cifra de marketing 100+ sino que la región Frankfurt (fra) está disponible desde el plan Hobbyist ($12/mes) y en las 6 nubes desde Startup ($75/mes). La distancia entre 9 regiones seleccionables y 100+ no es un error de redondeo sino que representan cosas distintas: las 9 son regiones efectivas para el selector de despliegue, y 100+ es cobertura global de marketing. Si el vault necesita despliegue en regiones fuera de las 9 seleccionables, requiere planes Startup+ y nubes específicas, lo que añade complejidad de costo y cumplimiento.

## [FRICTION]

> [[2026-1104-aiven-nueve-regiones-seleccionables-frente-al-claim-de-100-mas]] documenta la misma discrepancia entre el selector de 9 regiones y el claim de 100+ regiones, pero desde capturas anteriores (11-04). La captura del 2026-11-10 confirma que la discrepancia persiste, lo que valida que no es un error temporario sino un pattern sostenido de la página. Ambas lecturas pueden ser simultáneamente verdaderas — las 9 regiones son las efectivas para el selector de UI, y 100+ es cobertura global — pero para operaciones de despliegue concretas, la distinción práctica es que el vault está limitado a las 9 regiones seleccionables en planes inferiores y a todas las regiones en planes Startup+, lo que afecta decisiones de colocación y cumplimiento.

> [[2026-1102-aiven-sla-99-99-solo-desde-el-plan-startup]] establece que el SLA de 99.99% solo está disponible desde Startup, y el pattern de disponibilidad de nubes confirma que Startup es también el punto de entrada para acceder a nubes múltiples (AWS, Azure, UpCloud). La coincidencia de que Startup sea el plano de entrada para ambos SLA múltiple y multi-nube no es necesariamente causal, pero crea un patrón de "upsell simultáneo": para obtener SLA alto + nubes múltiples + regiones completas, el usuario debe upgrade a Startup, que es 15× el costo de Hobbyist.