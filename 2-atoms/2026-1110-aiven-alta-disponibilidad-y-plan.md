---
id: 2026-1110-aiven-alta-disponibilidad-y-plan
type: atom
certainty: solid
sources: [0-raw/archive/2026-11-10-aiven-pricing.md]
links: ["[[2026-1109-aiven-precio-todo-incluyente]]", "[[2026-1102-aiven-sla-99-99-solo-desde-el-plan-startup]]", "[[2026-1103-aiven-la-tabla-de-features-marca-todo-incluido-pero-las-tarjetas-de-plan-lo-desmenten]]"]
---

## Claim

High availability (HA) en Aiven solo está disponible a partir del plan Business ($180/mes) y superior: el plan Business incluye HA con 2 VMs dedicadas, y el plan Premium ($270/mes) añade un nodo standby secundario. Los planes Free, Developer, Hobbyist y Startup no incluyen HA, y su ausencia es un factor determinante en la evaluación de SLA de 99.99% vs "mejor esfuerzo".

## Why It Matters

Para cargas de trabajo de producción que requieren SLA de 99.99%, el salto a Business ($180/mes) no solo añade HA sino que también eleva las políticas de PITR de "backup único" a 2 días de retención. Para el vault, cuyo modelo de costo fijo es ≤ €4/mes, la inclusión de HA en Business representa un aumento de costo de 45×, lo que lo vuelve inaccesible sin reestructuración presupuestaria. La transición de "sin HA" a "con HA" es discontinuos: no hay plan intermedio que ofrezca HA parcial ni configuración opcional en los planes inferiores.

## [FRICTION]

> [[2026-1102-aiven-sla-99-99-solo-desde-el-plan-startup]] afirma que "el SLA de 99.99% de uptime sigue apareciendo solo en la tarjeta de Startup ($75/month)", pero el mismo átomo y la tabla de recursos indican que HA (high availability) solo está disponible desde Business ($180/mes). Estos claims no son contradictorios estrictamente — el SLA y la HA son conceptos relacionados pero distintos — sin embargo, la superposición en el lenguaje crea confusión: el SLA de 99.99% sin la infraestructura subyacente de HA puede no ser técnicamente sostenible, lo que sugiere que el claim de SLA en Startup es aspiracional o conditional on HA being added.

> [[2026-1103-aiven-la-tabla-de-features-marca-todo-incluido-pero-las-tarjetas-de-plan-lo-desmenten]] documenta que la tabla de features tiene filas vacías que no significan "incluido en todos los planes". La tabla HA confirma el patrón: la fila HA está vacía en Free-Startup y dice "Yes" en Business-Premium, seguimiento consistente de la política de inclusión por plan.