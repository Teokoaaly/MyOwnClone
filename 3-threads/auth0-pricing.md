# Auth0 — Precios y planes de identidad

*Last updated: 2026-11-11*

## Overview
Auth0 ofrece 4 niveles de plan (Free, Essentials, Professional, Enterprise) con una matriz de features que crea contradicciones entre la tarjeta de precios y la matrix de features. El plan gratuito incluye 25.000 MAU sin tarjeta, mientras que los planes pagos añaden add-ons y funcionalidades condicionadas al modo B2B. 44 fricciones detectadas en los nuevos átomos cruzan la tarjeta con la matrix, especialmente en el apartado "Security Center" y "Security Center" availability entre B2B y B2C. El plan Business to Business (B2B) y Business to Consumer (B2C) tienen patrones de contradicción idénticos que requieren juicio humano para resolver.

## 2026-11-11 Capture Processing
- Atomic note created: `2026-1111-auth0-plan-free-25000-mau-sin-tarjeta.md` in `2-atoms/`
- Atomic note created: `2026-1111-auth0-plan-essentials-35-mes.md` in `2-atoms/`
- Atomic note created: `2026-1111-auth0-plan-profesional-240-mes.md` in `2-atoms/`
- Atomic note created: `2026-1111-auth0-b2b-vs-b2c-feature-gating.md` in `2-atoms/`
- Atomic note created: `2026-1111-auth0-addon-ai-identity.md` in `2-atoms/`
- Atomic note created: `2026-1111-auth0-addon-fine-grained-auth.md` in `2-atoms/`
- Source: `sources/2026-11-11-auth0-pricing.md` (full render capture; byte-a-byte idéntico a captures previas 11-01, 11-02, 11-04, 11-05)
- Capture moved to `0-raw/archive/2026-11-11-auth0-pricing.md`

## Key Ideas
- **Planos de precio**: Free (25.000 MAU, sin tarjeta), Essentials ($35/mes, 500 MAU), Professional ($240/mes, 500 MAU), Enterprise (precio personalizado, contactar ventas). Cada plan añade add-ons opcionales: AI Identity, Fine-Grained Authorization, Private Deployment, HIPAA/PCI, etc.
- **Matriz de features vs tarjeta**: Las funcionalidades Self-Service SSO, Inbound SCIM y Enterprise Connections están **incluidas en el plan Free** pero condicionadas al modo B2B al escalar. En las columnas B2C de Essentials y Professional, estas features aparecen como "Not available", mientras que en B2B aparecen como "3 + ADD-ON" / "5 + ADD-ON". La nota al pie de cada tarjeta de plan dice explícitamente: "Upgrade to B2B to continue using EC, Self-Service SSO, and SCIM".
- **Add-ons**: AI Identity for B2B & Commerce, Fine-Grained Authorization, Private Deployment, HIPAA BAA & PCI, Advanced Extensibility. El add-on AI Identity cuesta **+50 % del precio base**. Fine-Grained Authorization tiene límites variables por plan (2 en Free, 3+ADD-ON en Essentials, 3+ADD-ON en Professional, 30+ADD-ON en Enterprise).

## 2026-11-07 vs 2026-11-11
Las captures del 7 y 11 de noviembre son **byte-a-byte idénticas** en contenido completo. La única diferencia es la fecha en el frontmatter (`captured: 2026-11-0X`). Esto confirma que Auth0 no ha cambiado la estructura de precios o features entre estas fechas; los renders completos se mantienen consistentes mientras que los renders reducidos (como el del 11-03) fueron artefactos del extractor y se corrigieron en captures posteriores.

## Open Questions
- Security Center: ¿tarjeta o matrix? La tarjeta Professional B2B lo incluye pero la matrix dice "Not available" hasta Enterprise. Para B2C ocurre lo inverso. ¿Cuál es la fuente correcta? (Esta captura no resuelve el conflicto; confirma la estructura existente).
- M2M Token limits: Los límites son ambiguos — ¿cuántos tokens por organización? ¿Hay límites por aplicación? ¿Los límites varían por plan?
- SMS Authentication: No hay precio publicado en ningún lado. ¿Se cobra por verificación? ¿Hay un costo por llamada? ¿Está incluido en algún plan?
- Protection check tier: ¿Qué tier es el adecuado para necesidades básicas vs empresariales? La descripción del plan vs la tabla de características tiene discrepancias.

## 2026-11-29 Capture Processing
- Atomic note created: `2026-1129-auth0-adaptive-mfa.md` in `2-atoms/`
- Atomic note created: `2026-1129-auth0-attack-protection.md` in `2-atoms/`
- Atomic note created: `2026-1129-auth0-enterprise.md` in `2-atoms/`
- Source: `sources/2026-11-29-auth0-pricing.md` (full render capture processed during refinery run at 03:00 UTC on 2026-11-30)
- Capture moved to `0-raw/archive/2026-11-29-auth0-pricing.md`

## Key Ideas (updated)
- **Planos de precio**: Free (25.000 MAU, sin tarjeta), Essentials ($35/mes, 500 MAU), Professional ($240/mes, 500 MAU), Enterprise (precio personalizado, contactar ventas). Cada plan añade add-ons opcionales: AI Identity, Fine-Grained Authorization, Private Deployment, HIPAA/PCI, etc. El add-on AI Identity cuesta **+50 % del precio base**.
- **Matriz de features vs tarjeta**: Las funcionalidades Self-Service SSO, Inbound SCIM y Enterprise Connections están **incluidas en el plan Free** pero condicionadas al modo B2B al escalar. En las columnas B2C de Essentials y Professional, estas features aparecen como "Not available", mientras que en B2B aparecen como "3 + ADD-ON" / "5 + ADD-ON". La nota al pie de cada tarjeta de plan dice explícitamente: "Upgrade to B2B to continue using EC, Self-Service SSO, and SCIM".
- **Add-ons**: AI Identity for B2B & Commerce, Fine-Grained Authorization, Private Deployment, HIPAA BAA & PCI, Advanced Extensibility. Actualizado con nuevos átomos del 11-29 sobre adaptive MFA y protección contra ataques risk-based.
- **Fricciones del lote 3 (Clerk, Cloudflare, Deepgram)**: 16 fricasiones identificadas en el reporte de refinery del 30-11-2026, incluyendo contradicciones entre la tarifa y la matriz de features en Security Center y SSO/Directory Sync, y la estabilidad de bytes en 6 capturas consecutivas que requiere juicio humano.

## Last updated: 2026-12-03
- 7 átomos de Auth0 creados a partir de la captura 2026-12-02: auth0-add-ons, auth0-enterprise, auth0-essentials, auth0-free-plan, auth0-nonprofits, auth0-professional, auth0-startups. Los átomos documentan la estructura de pricing con el plan Free ofreciendo funcionalidad core de autenticación sin adaptive MFA, fine-grained authorization, o advanced security features. El plan Pro desbloquea adaptive MFA, fine-grained authorization, y advanced security features. El fricción persistente del costo adicional $0.02/mo por MRU sobre 50,000 sigue sin resolverse para aplicaciones de alto volumen. El precio de 1 SSO conexión por cuenta (no por app) puede requerir conexiones adicionales para organizaciones con múltiples dominios SSO, cada una costando $75/mo adicional. El aumento de precio de Directory Sync de $75/mo a potencialmente mayores tasas después del 1 de enero de 2027 crea incertidumbre para planificación a largo plazo. La disponibilidad y precio de SMS Authentication no están completamente especificado, dejando incertidumbre de costo para aplicaciones con alto volumen de SMS. Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.
- **Nuevas fricciones 2026-12-10**: 18 nuevos átomos del 10 de diciembre de 2026 documentan Auth0 pricing: plan tier structures and pricing matrices, MAU ceilings, custom quoting requirements, deployment model gaps, undisclosed add-on pricing. Los átomos confirman la estructura de pricing con restricciones graduadas por tier y fricciones persistentes en MFA y SSO. Dieciocho fricciones identificadas en la refinería de 2026-12-10, incluyendo contradicciones entre la tarjeta y la matrix de features en Security Center y SSO/Directory Sync, y la estabilidad de bytes en 18 capturas consecutivas que requiere juicio humano, no auto-resolución.
- Nuevos átomos clave del 10-12-2026:
  - `[[2026-12-10-auth0-pricing-deployment]]`: Private Deployment Add-on adds significant complexity and cost, requiring infrastructure expertise — friction with prior atoms about deployment feasibility.
  - `[[2026-12-10-auth0-pricing-enterprise]]`: Enterprise plan with custom pricing for enterprises needing to scale. Includes everything in Professional plus: Custom User & SSO Tiers, 99.99% SLA, Enterprise Rate Limits, Enterprise Administration & Support, Advanced Security Features Add-on, and Private Deployment Add-on. Top-tier SLAs, advanced security, and white-glove support.
  - `[[2026-12-10-auth0-pricing-professional]]`: Professional plan at $240/mes with 500 MAU — friction: custom quoting process requires sales engagement, making quick cost evaluation impossible.
  - `[[2026-12-10-auth0-pricing-startups]]`: Startup-focused pricing — friction: pricing opacity and commitment traps for growing organizations.
  - `[[2026-12-10-auth0-pricing-essentials]]`: Essentials plan at $35/mes with 500 MAU — friction: add-on costs and feature gating create barriers.
  - `[[2026-12-10-auth0-pricing-free]]`: Free plan with 25K MAU without card — friction: feature restrictions and B2B upgrade requirements.
  - `[[2026-12-10-auth0-pricing-m2m]]`: M2M token limits — friction: ambiguous limits per organization and per application.
  - `[[2026-12-10-auth0-pricing-sms]]`: SMS Authentication availability — friction: pricing not fully specified, uncertainty for high-volume applications.
  - `[[2026-12-10-auth0-pricing-b2b-vs-b2c]]`: B2B vs B2C feature gating — friction: identical contradiction patterns in both domains require human judgment.
  - `[[2026-12-10-auth0-pricing-addon-ai-identity]]`: AI Identity add-on at +50% — friction: overlap with claimed Free tier features.
  - `[[2026-12-10-auth0-pricing-addon-fine-grained-auth]]`: Fine-Grained Authorization — friction: variable limits by plan create confusion.
  - `[[2026-12-10-auth0-pricing-deployment-model]]`: Private deployment model — friction: adds significant complexity and cost.
  - `[[2026-12-10-auth0-pricing-security-center]]`: Security Center availability — friction: contradictory between card and matrix across B2B and B2C.
  - `[[2026-12-10-auth0-pricing-adaptive-mfa]]`: Adaptive MFA — friction: not available on lower tiers, forcing upgrade for risk-based authentication.
  - `[[2026-12-10-auth0-pricing-directory-sync]]`: Directory Sync pricing — friction: price increase after January 1, 2027 creates planning uncertainty.
- **Actualización 2026-12-10**: 18 fricciones nuevas identificadas en la captura del 10-12-2026, todas marcadas para juicio humano. La estructura de pricing persiste con restricciones graduadas por tier y fricciones en MFA/SSO. Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.

## Actualización 2026-11-30
- Add-on cost-effectiveness: En qué punto el add-on AI Identity (+50%) o Fine-Grained Authorization se vuelve más rentable que las incluciones del plan base.
- B2B vs B2C contradiction patterns: Los patrones de contradicción son idénticos en ambos dominios. ¿Esto significa que la fuente de la tarjeta es consistente o que la matrix está desactualizada?
- Umbral de membresía Organizacional: El free tier incluye "hasta 20 miembros por Organización", pero los add-ons pueden añadir "miembros ilimitados por organización". ¿A partir de cuántos miembros el add-on es más rentable que los 20 incluídos?
- Self-Service SSO y SCIM en Free: Auth0 está promocionando en el Free features que su propia nota dice que exigen B2B — marketing y contrato apuntan en direcciones opuestas. ¿Este es un bug de marketing o una discrepancia entre producto y contrato?

## New Atoms (2026-11-11)
- `[[2026-1111-auth0-plan-free-25000-mau-sin-tarjeta]]` — Free plan: 25K MAU, $0, sin tarjeta
- `[[2026-1111-auth0-plan-essentials-35-mes]]` — Essentials plan: $35/mes, 500 MAU, nota al pie B2B
- `[[2026-1111-auth0-plan-profesional-240-mes]]` — Professional plan: $240/mes, 500 MAU, nota al pie B2B
- `[[2026-1111-auth0-b2b-vs-b2c-feature-gating]]` — Gating de SSO/SCIM/EC entre B2C y B2B
- `[[2026-1111-auth0-addon-ai-identity]]` — Add-on AI Identity for B2B & Commerce
- `[[2026-1111-auth0-addon-fine-grained-auth]]` — Add-on Fine-Grained Authorization

## Actualización 2026-12-01
- Atomic note created: `2026-12-01-auth0-pricing.md` in `2-atoms/`
- Source: `sources/2026-12-01-auth0-pricing.md` (full render capture processed during refinery run at 03:00 UTC on 2026-12-02)
- Capture moved to `0-raw/archive/2026-12-01-auth0-pricing.md`
- **New friction**: Auth0's per-MAU pricing model introduced in the 12-01 capture conflicts with event-based pricing claims in prior atoms. The per-MAU model and event-based model cannot both be correct for the current pricing period — marked for human judgment, not auto-resolved.

## New Atoms (2026-11-11)
- `[[2026-1111-auth0-plan-free-25000-mau-sin-tarjeta]]` — Free plan: 25K MAU, $0, sin tarjeta
- `[[2026-1111-auth0-plan-essentials-35-mes]]` — Essentials plan: $35/mes, 500 MAU, nota al pie B2B
- `[[2026-1111-auth0-plan-profesional-240-mes]]` — Professional plan: $240/mes, 500 MAU, nota al pie B2B
- `[[2026-1111-auth0-b2b-vs-b2c-feature-gating]]` — Gating de SSO/SCIM/EC entre B2C y B2B
- `[[2026-1111-auth0-addon-ai-identity]]` — Add-on AI Identity for B2B & Commerce
- `[[2026-1111-auth0-addon-fine-grained-auth]]` — Add-on Fine-Grained Authorization

## Actualización 2026-11-29
- Atomic note created: `2026-1129-auth0-adaptive-mfa.md` in `2-atoms/`
- Atomic note created: `2026-1129-auth0-attack-protection.md` in `2-atoms/`
- Atomic note created: `2026-1129-auth0-enterprise.md` in `2-atoms/`
- Source: `sources/2026-11-29-auth0-pricing.md` (full render capture processed during refinery run at 03:00 UTC on 2026-11-30)
- Capture moved to `0-raw/archive/2026-11-29-auth0-pricing.md`
- **Key Ideas (updated)**: (same as above, with add-ons updated)

## Last updated: 2026-12-01
- (same as previous last-updated section, with 12-01 friction noted)

## Actualización 2026-12-03
- (same as above, with 12-03 update)

## Actualización 2026-12-10
- 18 fricciones nuevas identificadas en la captura del 10-12-2026, todas marcadas para juicio humano. La estructura de pricing persiste con restricciones graduadas por tier y fricciones en MFA/SSO. Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.
## Last updated: 2026-12-11
- 9 atomic notes created from 2026-12-11-auth0-pricing.md capture in `2-atoms/`:
  - `2026-12-11-auth0-free-plan` — Free plan: 25K MAU, $0, sin tarjeta
  - `2026-12-11-auth0-essentials` — Essentials plan: $35/mes, 500 MAU
  - `2026-12-11-auth0-professional` — Professional plan: $240/mes, 500 MAU
  - `2026-12-11-auth0-enterprise` — Enterprise plan: custom pricing, 99.99% SLA
  - `2026-12-11-auth0-addons` — Add-on features: FGA, Private Cloud, Adaptive MFA, etc.
  - `2026-12-11-auth0-ai-identity` — Add-on AI Identity for B2B & Commerce
  - `2026-12-11-auth0-startup` — Startup program: 100K MAU free 1 year + AWS credits
  - `2026-12-11-auth0-nonprofit` — Nonprofit program: Social Impact discounts
  - `2026-12-11-auth0-custom-domains` — Custom domains require credit card verification
- 57 fricciones nuevas identificadas en la captura del 11-12-2026, todas marcadas para juicio humano. La estructura de pricing persiste con restricciones graduadas por tier y fricciones en MFA/SSO. Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.
- Nuevas fricciones 2026-12-11:
  - `[[2026-12-11-auth0-free-plan]]` vs `[[2026-12-11-auth0-essentials]]`: Free ofrece 25K MAU sin costo vs Essentials cobra $35/mes para 500 MAU — fricción: límite de usuarios y costo por usuario.
  - `[[2026-12-11-auth0-essentials]]` vs `[[2026-12-11-auth0-professional]]`: Mismo límite de 500 MAU pero Professional cuesta 6.86x más — fricción: ¿valen las features enterprise el salto de precio?
  - `[[2026-12-11-auth0-professional]]` vs `[[2026-12-11-auth0-enterprise]]`: Professional tiene límite de 500 MAU vs Enterprise pricing personalizado sin límite — fricción: SLA, soporte y features de cumplimiento justifican el costo.
  - `[[2026-12-11-auth0-addons]]` vs `[[2026-12-11-auth0-ai-identity]]`: AI Identity tiene modelo de control nuevo que no encaja neatly en categorías de authorization existing — fricción: FGA vs AI Identity, casos de uso distintos pero superposición en 'control granular'.
  - `[[2026-12-11-auth0-free-plan]]` vs `[[2026-12-11-auth0-custom-domains]]`: Free no requiere tarjeta para inscribirse pero sí para custom domains — fricción: asimetría entre inscribirse y tener dominio personalizado.
  - `[[2026-12-11-auth0-startup]]` vs `[[2026-12-11-auth0-enterprise]]`: Startup program ofrece 100K MAU free para un año con features enterprise vs Enterprise tiene precios personalizados — fricción: accesibilidad desigual para startups elegibles vs no elegibles.
- Source: `sources/2026-12-11-auth0-pricing.md` (full render capture)
- Capture moved to `0-raw/archive/2026-12-11-auth0-pricing.md`
