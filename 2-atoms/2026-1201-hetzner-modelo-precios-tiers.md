---
id: 2026-12-01-hetzner-modelo-precios-tiers
type: atom
certainty: solid
sources: [sources/2026-12-01-hetzner-cloud.md]
links: ["[[2026-1023-hetzner-cpx02-1-vcpu-5-99-al-mes]]", "[[2026-1103-hetzner-cinco-capturas-estabilidad-catalogo-vs-widgets-dinamicos"]]
---

## Claim
Hetzner Cloud ofrece tres planes tarifarios diferenciados —Cost-Optimized, Regular Performance y Dedicated— todos con un precio de entrada de €5,99/mes (CPX02 1 vCPU AMD) y recursos compartidos o dedicados según la familia, lo que permite escalar desde entornos de prueba hasta cargas de producción con un modelo de precios predecible por VM.

## Why It Matters
El vault fija su presupuesto de infraestructura en ≤ €4/mes, pero la realidad de Hetzner muestra que el punto de entrada es €5,99/mes —un 49 % por encima del techo presupuestario. Esto importa porque el modelo de tres bandas (cost-optimized / regular / dedicated) clarifica en qué punto el hosting deja de ser "barato" para convertirse en un coste de plataforma estructural, y ayuda a los tenants a decidir en qué familia desplegar según su tolerancia al precio y su necesidad de previsibilidad de CPU.

## [FRICTION]
> [[2026-1023-hetzner-costes-por-categoria-vs-infraestructura-propia]] afirma que "no existe ninguna categoría de infraestructura" en el back-office de plataforma, y el hosting de €5,99/mes no aparece en el corte por categorías documentado. Este átomo presenta el modelo de tres tiers de Hetzner como una estructura de costes visible y clasificado, lo que contradice la creencia de que los costes de infraestructura están oculta o absorbidos silenciosamente. Ambas afirmaciones no pueden ser completamente correctas: o el modelo de tiers de Hetzner se imputa dentro de `categoryPlatformOps` sin desglose visible, o el back-office del vault no captura el desglose por proveedor que el modelo de tiers revela. Marcado para juicio humano, no auto-resuelto.
