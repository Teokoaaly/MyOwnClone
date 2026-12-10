---
id: 2026-1129-clerk-conexiones-faq-frente-a-tabla
type: atom
certainty: solid
sources: [sources/2026-11-29-clerk-pricing.md]
links: ["[[2026-1104-clerk-la-faq-dice-una-conexion-enterprise-pero-la-tabla-dos]]", "[[2026-1129-clerk-sexta-captura-identica-byte-a-byte]]"]
---
## Claim
La FAQ de `clerk.com/pricing` dice "Clerk Pro is $20/mo billed annually and includes **1 Enterprise connection**", mientras que la tabla "Full price breakdown" dice "SSO connections: **1 connection included per app**" y "Directory Sync connections: **1 connection included per app**". Esta contradicción estructural persiste en la sexta captura consecutiva (2026-11-29).

## Why It Matters
La FAQ sugiere que se incluye 1 conexión Enterprise total, mientras que la tabla incluye 1 conexión SSO por app y 1 conexión Directory Sync por app. Para un tenant con 2 aplicaciones, esto significa 2 conexiones SSO y 2 conexiones Directory Sync según la tabla, versus 1 conexión Enterprise total según la FAQ. La discrepancia afecta el cálculo de costes adicionales para conexiones SSO/Directory Sync adicionales.

## [FRICTION]
> [[2026-1104-clerk-la-faq-dice-una-conexion-enterprise-pero-la-tabla-dos]] (escrita hace días) ya Dokumentó esta contradicción entre FAQ y tabla. Este átomo la confirma por sexta captura consecutiva: la discrepancia persiste sin corrección a través de todas las capturas (10-31, 11-01, 11-02, 11-04, 11-05, 11-29). La tabla y la FAQ hablan de tipos de conexión distintos pero no alineados. Ambas no pueden ser completamente correctas en su conteo. Marcado para juicio humano, no auto-resuelto.

## Nota de verificación
Frase verbatim de `sources/2026-11-29-clerk-pricing.md` (tabla "Full price breakdown"): "SSO connections | 1 | Unlimited | Unlimited" y "Directory Sync connections | 1 | Included | Included". La FAQ correspondientemente dice: "1 Enterprise connection included" en la sección Pro.