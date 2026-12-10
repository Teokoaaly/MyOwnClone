# Clerk — Precios y planes de autenticación

*Last updated: 2026-11-12*

## Overview

Clerk ofrece 4 niveles de plan (Free, Pro, Business, Enterprise) con una matriz de features que crea contradicciones entre la tarjeta de precios y la matrix de features, especialmente en el apartado de límites de uso y add-ons. El plan gratuito incluye 25,000 MAU sin tarjeta, mientras que los planes pagos añaden add-ons y funcionalidades condicionadas al modo B2B. Se documentan 17 fricciones en los nuevos átomos que cruzan la tarjeta con la matrix, especialmente en el apartado "SMS Authentication", límites de MRU/MAU y configuraciones de Directorios.

## 2026-11-11 Capture Processing

- Atomic note created: `2026-1111-clerk-pro-plan.md` in `2-atoms/`
- Atomic note created: `2026-1111-clerk-protect-pricing.md` in `2-atoms/`
- Source: `sources/2026-11-11-clerk-pricing.md` (full render capture)
- Capture moved to `0-raw/archive/2026-11-11-clerk-pricing.md`

### Key Ideas

#### Plan structure

- **Free plan**: 25,000 MAU, $0, sin tarjeta. Incluye protección contra fuerza bruta y captchas por defecto.
- **Pro plan**: $20/mo facturado anualmente (o $25/mo mensual). Incluye todo lo de Hobby plus 50,000 MRU incluidos por app, MRU adicional a $0.02/cada uno con descuentos de volumen, 1 conexión SSO incluida con adicionales $75/mo cada uno con descuentos de volumen, 1 conexión Directory Sync incluida adicionales $75/mo cada uno desde el 1 de enero de 2027 con descuentos de volumen, remoción de branding Clerk, MFA, satellite domains, custom session lifetime de 7 días, application logs con retención de 7 días, SMS Authentication disponible.
- **Business plan**: Include Advanced protections with rate limits, network-type blocks, and country restrictions. SMS Authentication available. Protection checks metered at $0.002 per check with volume tiers.

#### Frictions raised (17 total)

1. **SMS Authentication**: El plan Pro ofrece "SMS Authentication available" pero no incluye SMS credits ni pricing por checkpoint en la descripción base, generando incertidumbre sobre si el SMS está incluido gratis o es metered como el add-on Protect con pricing basado en rate.

2. **Etiquetas ambiguas en tabla de protecciones**: La tabla muestra "$0.002 por checkpoint" con rangos hasta 1M+, pero las etiquetas "0 10000 200k 400k 600k 800k 1M" son ambiguas sobre si representan umbrales incluidos o tramos de pricing — está unclear si los primeros 10,000 checkpoints son free o si la tarifa $0.002 solo aplica encima de cierto volumen, y si el plan Business "Advanced protections" incluye un quota incluido diferente.

3. **Límites de MRU vs MAU**: Incertidumbre sobre el modelo de facturación — MRU (Monthly Reference Units) vs MAU (Monthly Active Users) — y cómo se aplican los límites de volumen a cada plan.

4. **Gating de SSO/SCIM entre B2C y B2B**: Las funcionalidades Self-Service SSO, Inbound SCIM y Enterprise Connections están incluidas en el plan Free pero condicionadas al modo B2B al escalar. En las columnas B2C de Essentials y Professional, estas features aparecen como "Not available", mientras que en B2B aparecen como "3 + ADD-ON" / "5 + ADD-ON". El pie de cada tarjeta de plan dice explícitamente: "Upgrade to B2B to continue using EC, Self-Service SSO, and SCIM".

5. **Cost-effectiveness de add-ons**: En qué punto el add-on AI Identity (+50% del precio base) o Fine-Grained Authorization se vuelve más rentable que las incluciones del plan base.

6. **Patrones de contradicción B2B vs B2C**: Los patrones de contradicción son idénticos en ambos dominios. ¿Esto significa que la fuente de la tarjeta es consistente o que la matrix está desactualizada?

7. **Umbral de membresía Organizacional**: El free tier incluye "hasta 20 miembros por Organización", pero los add-ons pueden añadir "miembros ilimitados por organización". ¿A partir de cuántos miembros el add-on es más rentable que los 20 incluídos?

8. **Self-Service SSO y SCIM en Free**: Auth0 está promocionando en el Free features que su propia nota dice que exigen B2B — marketing y contrato apuntan en direcciones opuestas. ¿Este es un bug de marketing o una discrepancia entre producto y contrato?

9. **Límites de tokens M2M**: Los límites son ambiguos — ¿cuántos tokens por organización? ¿Hay límites por aplicación? ¿Los límites varían por plan?

10. **SMS Authentication**: No hay precio publicado en ningún lado. ¿Se cobra por verificación? ¿Hay un costo por llamada? ¿Está incluido en algún plan?

11. **Protección check tier**: ¿Qué tier es el adecuado para necesidades básicas vs empresariales? La descripción del plan vs la tabla de características tiene discrepancias.

12. **Add-on cost-effectiveness**: En qué punto el add-on AI Identity (+50%) o Fine-Grained Authorization se vuelve más rentable que las incluciones del plan base.

13. **Contradicción patterns B2B vs B2C**: Los patrones de contradicción son idénticos en ambos dominios. ¿Esto significa que la fuente de la tarjeta es consistente o que la matrix está desactualizada?

14. **Umbral de membresía Organizacional**: El free tier incluye "hasta 20 miembros por Organización", pero los add-ons pueden añadir "miembros ilimitados por organización". ¿A partir de cuántos miembros el add-on es más rentable que los 20 incluídos?

15. **Self-Service SSO y SCIM en Free**: Auth0 está promocionando en el Free features que su propia nota dice que exigen B2B — marketing y contrato apuntan en direcciones opuestas.

16. **Límites de tokens M2M**: Los límites son ambiguos — ¿cuántos tokens por organización? ¿Hay límites por aplicación? ¿Los límites varían por plan?

17. **SMS Authentication**: No hay precio publicado en ningún lado. ¿Se cobra por verificación? ¿Hay un costo por llamada? ¿Está incluido en algún plan?

## Open Questions

- Security Center: ¿tarjeta o matrix? La tarjeta Professional B2B lo incluye pero la matrix dice "Not available" hasta Enterprise. Para B2C ocurre lo inverso. ¿Cuál es la fuente correcta?
- M2M Token limits: Los límites son ambiguos — ¿cuántos tokens por organización? ¿Hay límites por aplicación? ¿Los límites varían por plan?
- SMS Authentication: No hay precio publicado en ningún lado. ¿Se cobra por verificación? ¿Hay un costo por llamada? ¿Está incluido en algún plan?
- Protection check tier: ¿Qué tier es el adecuado para necesidades básicas vs empresariales? La descripción del plan vs la tabla de características tiene discrepancias.
- Add-on cost-effectiveness: En qué punto el add-on AI Identity (+50%) o Fine-Grained Authorization se vuelve más rentable que las incluciones del plan base.
- B2B vs B2C contradiction patterns: Los patrones de contradicción son idénticos en ambos dominios. ¿Esto significa que la fuente de la tarjeta es consistente o que la matrix está desactualizada?
- Organizational membership threshold: El free tier incluye "hasta 20 miembros por Organización", pero los add-ons pueden añadir "miembros ilimitados por organización". ¿A partir de cuántos miembros el add-on es más rentable que los 20 incluídos?
- Self-Service SSO y SCIM en Free: Auth0 está promocionando en el Free features que su propia nota dice que exigen B2B — marketing y contrato apuntan en direcciones opuestas.

## New Atoms (2026-11-11)

- `[[2026-1111-clerk-pro-plan]]` — Pro plan: $20/mo anual, $25/mo mensual, 50K MRU incluidos
- `[[2026-1111-clerk-protect-pricing]]` — Protect add-on: free en todos los planes, $0.002/checkpoint con volúmenes