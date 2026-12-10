---
id: 2026-1129-clerk-cuota-por-app-frente-a-global-en-faq
type: atom
certainty: solid
sources: [sources/2026-11-29-clerk-pricing.md]
links: ["[[2026-1104-clerk-cuota-por-app-en-la-tabla-pero-global-en-la-faq]]", "[[2026-1129-clerk-sexta-captura-identica-byte-a-byte]]"]
---
## Claim
La tabla "Full price breakdown" de `clerk.com/pricing` dice "Included MRUs … 50,000 **per app**", mientras que la FAQ dice "Once you exceed **50,000 monthly retained users** you will be required to upgrade to the Pro plan". Esta contradicción estructural persiste en la sexta captura consecutiva (2026-11-29), confirmando que la página cobra por app retenido mientras la FAQ cobra por user retenido globalmente.

## Why It Matters
Para un tenant con múltiples aplicaciones, el coste real depende de si se interpreta "per app" (50K MRU por cada app) o global (50K MRU total en todas las apps). Esto afecta directamente el presupuesto de identidad: 3 apps con 20K MRU cada uno = 60K total bajo la lectura global, pero solo 60K bajo la lectura por app si cada app está dentro de su límite. La FAQ's umbral de upgrade es más restrictivo para multi-app setups.

## [FRICTION]
> [[2026-1104-clerk-cuota-por-app-en-la-tabla-pero-global-en-la-faq]] (escrita hace días) ya Dokumentó esta contradicción entre tabla y FAQ. Este átomo la confirma por sexta captura consecutiva: la discrepancia no se corrige con el tiempo, sino que se consolida como una propiedad estructural de la página de precios de Clerk. Ambas lecturas no pueden ser completamente correctas simultáneamente para tenants con múltiples apps. Marcado para juicio humano, no auto-resuelto.

## Nota de verificación
Frase verbatim de `sources/2026-11-29-clerk-pricing.md` (línea de la tabla "Full price breakdown"): "Included MRUs | 50,000 per app | 50,001 - 100,000 $0.02/mo each; 100,001 - 1,000,000 $0.018/mo each; 1,000,001 - 10,000,000 $0.015/mo each; 10,000,001+ $0.012/mo each". La FAQ correspondientemente dice: "Once you exceed 50,000 monthly retained users you will be required to upgrade to the Pro plan".