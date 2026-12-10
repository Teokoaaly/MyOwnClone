---
id: 2026-12-06-twilio-sendgrid-sobregastos-y-descuentos
type: atom
certainty: solid
sources: [sources/2026-12-06-www-twilio-com-7892d98312d5f900-cache.md]
links: ["[[2026-10-29-twilio-sendgrid-email-api-pricing]]", "[[2026-1029-sendgrid-sin-precios-publicados]]"]
---

## Claim

Twilio SendGrid Email API cobra **sobregastos** cuando se excede el límite del plan: las pastillas de actividad adicional se pueden comprar para historial de emails (hasta 30 días), y los overage charges "may apply on top of your monthly rate" según la FAQ. El costo de escalar de Essentials a Pro representa un **aumento de 4.5x** ($19.95 → $89.95/mo), y el free trial limita a 100 emails/día, lo que lo hace insuficiente para evaluaciones de carga de trabajo reales. Los descuentos por volumen entran en juego al escalar más allá de los umbrales incluidos, pero no están públicamente enumerados en la page de pricing.

## Why It Matters

Los sobregastos crean incertidumbre de costos para proyectos con volúmenes variables: si un usuario envía consistentemente por encima de su límite de plan, los charges adicionales pueden superar rápidamente la tarifa del plan superior. El gran salto de Essentials a Pro (4.5x) obliga a una evaluación cuidadosa de si las características adicionales justifican el costo, o si una estrategia de múltiples planes Essentials sería más económica que un solo plan Pro. El free trial de 60 días con 100 emails/día sirve para testing básico pero no para validación de carga de trabajo a largo plazo.

## [FRICTION]

> [[2026-1029-sendgrid-sin-precios-publicados]] (escrita el 2026-10-29) afirma que sendgrid.com/en-us/pricing no publica "ninguna cifra" y delega los precios en twilio.com. Esta captura del 2026-12-06 muestra explícitamente tres rangos de precios públicamente visibles ($0, $19.95, $89.95) más Premier a solicitud. Esto no es necesariamente un conflicto — la página puede haber añadido cifras visibles desde octubre — pero sí representa un cambio en la experiencia del usuario: quien esperaba encontrar precios claros en sendgrid.com ahora encuentra un embudo de cualificación que requiere hacer clic y proporcionar información antes de ver los precios. El vault registra ambos datos como correctos para sus respectivas fechas, pero la discrepancia en la usabilidad de la page es notable. Marcado para juicio humano, no auto-resuelto.
