---
id: 2026-1106-clerk-faq-precio-12-preguntas-y-respuestas
type: atom
certainty: solid
sources: [sources/2026-11-06-clerk-pricing.md]
links: ["[[2026-1105-clerk-las-tres-contradicciones-internas-se-reproducen-en-la-quinta-captura]]", "[[2026-1104-clerk-compara-con-auth0-con-cifras-b2c-que-el-vault-mide-como-b2b]]"]
---
## Claim

La sección de Preguntas & Respuestas sobre precios de `clerk.com/pricing` (captura del 2026-11-06) contiene 12 preguntas y respuestas verificables: (1) "Is Clerk cheaper than Auth0?" — Clerk afirma ser más barato para muchos equipos SaaS, con Pro a $20/mo anual y 50K MRUs; (2) "What happens when I exceed the first 50,000 monthly retained users or 100 monthly retained organizations?" — se requiere upgrade a Pro/ B2B add-on, con gracia de un mes; (3) "Is there a free trial?" — features Pro disponibles en instancia de desarrollo; (4) "What is 'First Day Free'?" — el primer día es gratis, no se cuenta como MRU; (5) "What is considered a monthly retained user?" — visita al menos un día después de inscribirse; (6) "What is considered a monthly retained organization?" — organización con ≥2 miembros y ≥1 MRU; (7) "Is Clerk good for B2C apps?" — depende del tipo de app, ARPU, y si la retención mapea a ingresos; (8) "What happens to my Clerk bill if my app goes viral?" — se factura por MRU, no por signups/raw MAU, hay gracia de un mes; (9) "Does Clerk offer migration assistance?" — incluido en plan Enterprise; (10) "Can I export my data?" — export directo desde el dashboard; (11) "Support" — niveles de soporte por plan; (12) preguntas sobre HIPAA, SOC2, y DPA.

## Why It Matters

Estas 12 preguntas forman el mecanismo oficial de autoayuda y clarificación de dudas del pricing page de Clerk. Para MyOwnClone, la pregunta "Is Clerk cheaper than Auth0?" es decisiva: el átomo `2026-1104-clerk-compara-con-auth0-con-cifras-b2c-que-el-vault-mide-como-b2b` ya estableció que las cifras B2C de Clerk ($35/$240 Auth0) no coinciden con las B2B del vault ($150/$800). La captura 2026-11-06 reproduce el texto idéntico, confirmando que la versión de marketing de "más barato que Auth0" se sostiene únicamente en el tramo B2C. Para aplicaciones B2B/empresariales, la comparación real es Auth0 $150/$800 vs Clerk $20 + add-ons, desplazando el ahorro aparente a favor de Auth0 en ese segmento. Además, la pregunta "What happens when I go viral?" documenta el mecanismo de protección: gracia de un mes y precios de overage publicados ($0.02/MRU descending tiers), lo que mitiga el riesgo de crecimiento inesperado.

## [FRICTION]

> [[2026-1104-clerk-compara-con-auth0-con-cifras-b2c-que-el-vault-mide-como-b2b]] deja abierta la fricción de si $35 y $240 son cifras B2C o B2B, con dos lecturas posibles: artefacto de render o cambio real de precio. Este átomo del 11-06 reproduce el texto literal de la FAQ, pero no resuelve la cuestión de si Clerk está comparando en B2C o B2B al leer la FAQ. La fricción permanece: la FAQ podría estar simplificando para lectores no técnicos, o podría estar intencionalmente comparando contra el tramo B2C más favorable de Auth0.

> La pregunta "Is Clerk good for B2C apps?" recibe una respuesta condicional: "It depends on the type of B2C app". Esto crea fricción con la creencia de que Clerk es "good for B2C" o "bad for B2C" de manera binaria. La respuesta operativa es: Clerk es adecuado para B2C de pago, prosumer, marketplaces, comunidades y suscripción cuando la retención mapea a ingresos; para audiencias gratuitas masivas o apps con muy bajo ARPU, alternativas como Supabase Auth o Firebase Auth pueden ser más baratas. Esta distinción matizada no aparece como afirmación binaria en ninguna otro átomo del vault, lo que la convierte en un nuevo punto de fricción operativa no resuelto.