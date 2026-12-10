---
id: 2026-1110-aiven-planos-y-recursos
type: atom
certainty: solid
sources: [0-raw/archive/2026-11-10-aiven-pricing.md]
links: ["[[2026-1109-aiven-precio-todo-incluyente]]", "[[2026-1102-aiven-sla-99-99-solo-desde-el-plan-startup]]", "[[2026-1103-aiven-la-tabla-de-features-marca-todo-incluido-pero-las-tarjetas-de-plan-lo-desmenten]]"]
---

## Claim

Aiven ofrece 6 planes de precios (Free, Developer, Hobbyist, Startup, Business, Premium) con asignaciones de recursos escalonadas: el plan Free incluye 1 VM, 1 CPU, 1 GB RAM y 1 GB de almacenamiento; Developer eleva el almacenamiento a 8 GB; Hobbyist mantiene 1 VM, 1 CPU y 1 GB RAM con 8 GB de almacenamiento; Startup y Business ofrecen 2-32 CPU y 4-192 GB RAM con 80 GB-11 TB de almacenamiento, y Premium añade un tercer VM dedicado; los planes Startup y superiores incluyen 99.99% de uptime SLA.

## Why It Matters

El recurso más limitante varía por plan: los planes Free-Developer-Hobbyist están restringidos a 1 GB RAM y 1 CPU, lo que los convierte en cuellos de botella para cargas de trabajo que requieren más potencia. El salto a Startup ($75/mes) desbloquea recursos escalables (hasta 32 CPU, 192 GB RAM) y 80 GB-11 TB de almacenamiento, pero introduces un SLA de 99.99% que no está disponible en los planes inferiores. Para el vault, cuyo presupuesto de infra es ≤ €4/mes ([[2026-1023-hetzner-presupuesto-4-euros-no-alcanza]]), los planes Free-Developer-Hobbyist son las únicas opciones viables, aunque con limitaciones técnicas claras.

## [FRICTION]

> [[2026-1109-aiven-precio-todo-incluyente]] afirma que la tarifa horaria incluye el servicio operation, pero [[2026-1102-aiven-sla-99-99-solo-desde-el-plan-startup]] establece que el SLA de 99.99% solo está disponible desde el plan Startup ($75/mes). Ambas pueden ser compatibles — la tarifa horaria cubre la operación del servicio, mientras que el SLA es una garantía de disponibilidad separada que requiere plan upgrade. Sin embargo, para usuarios con presupuestos rigurosos, el costo efectivo de alcanzar el SLA es más de 18× el presupuesto de ≤ €4/mes, lo que crea una barrera de entrada práctica que la afirmación "all-inclusive" no make explícita.

> [[2026-1103-aiven-la-tabla-de-features-marca-todo-incluido-pero-las-tarjetas-de-plan-lo-desmenten]] señala que las filas vacías en la tabla de features no equivalen a "incluido en todos los planes", ya que connection pooling está explícitamente desmentido en las tarjetas de Free y Developer. La tabla de recursos confirma esto: los planes Free y Developer tienen features limitadas por diseño, no por omisión temporal.