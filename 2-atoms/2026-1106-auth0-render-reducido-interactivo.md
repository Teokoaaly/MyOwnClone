---
id: 2026-1106-auth0-render-reducido-interactivo
type: atom
certainty: solid
sources: [sources/2026-11-06-auth0-pricing.md]
links: ["[[2026-1105-auth0-render-completo-identico-por-sexta-captura-consecutiva]]", "[[2026-1101-auth0-precios-por-mau-no-por-evento]]"]
---

## Claim
La captura de `auth0.com/pricing` del **2026-11-06** utiliza un **render reducido/interactivo** (2523 palabras, selector "WHAT IS YOUR USE CASE?") en lugar del render completo con feature matrix (4068 palabras, 597 líneas) que se ve en capturas previas como la del 11-05. El extractor alterna entre render completo y render reducido según el día, y el contenido mostrado cambia según la pestaña B2B o B2C seleccionada.

## Why It Matters
Esta variación de render afecta la base probatoria del vault: **las cifras y features mostradas en 11-06 no son comparables directamente con las de 11-05 u otros renders completos**, porque la página alterna entre dos modos de presentación. La consecuencia operativa es que cualquier átomo que cite precios o features de Auth0 debe especificar qué render (completo o reducido) y qué pestaña (B2B o B2C) observa, ya que el mismo URL produce contenido distinto. Esto refuerza la regla existente de [[2026-1105-auth0-render-completo-identico-por-sexta-captura-consecutiva]] de fechar cifras por render en lugar de asumir estabilidad automática.

## [FRICTION]
> [[2026-1105-auth0-render-completo-identico-por-sexta-captura-consecutiva]] (escrita el 11-05) asume que el contenido de auth0.com/pricing es estable y byte-a-byte idéntico en renders completos desde 11-01. Este átomo presiza que **no todos los renders son iguales**: 11-06 es un render reducido con estructura distinta, lo que significa que el patrón de estabilidad se aplica solo a los renders completos, no a los reducidos. La conclusión operativa del átomo viejo (estabilidad de cifras en renders completos) se mantiene, pero debe restringirse al modo completo, no al reducido.