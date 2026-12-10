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

## Last updated: 2026-11-30
- Add-on cost-effectiveness: En qué punto el add-on AI Identity (+50%) o Fine-Grained Authorization se vuelve más rentable que las incluciones del plan base.
- B2B vs B2C contradiction patterns: Los patrones de contradicción son idénticos en ambos dominios. ¿Esto significa que la fuente de la tarjeta es consistente o que la matrix está desactualizada?
- Umbral de membresía Organizacional: El free tier incluye "hasta 20 miembros por Organización", pero los add-ons pueden añadir "miembros ilimitados por organización". ¿A partir de cuántos miembros el add-on es más rentable que los 20 incluídos?
- Self-Service SSO y SCIM en Free: Auth0 está promocionando en el Free features que su propia nota dice que exigen B2B — marketing y contrato apuntan en direcciones opuestas. ¿Este es un bug de marketing o una discrepancia entre producto y contrato?

## 2026-12-01 Capture Processing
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

## Actualización 2026-12-03
- 7 átomos de Auth0 creados a partir de la captura 2026-12-02: auth0-add-ons, auth0-enterprise, auth0-essentials, auth0-free-plan, auth0-nonprofits, auth0-professional, auth0-startups. Los átomos documentan la estructura de pricing con el plan Free ofreciendo funcionalidad core de autenticación sin adaptive MFA, fine-grained authorization, o advanced security features. El plan Pro desbloquea adaptive MFA, fine-grained authorization, y advanced security features. El fricción persistente del costo adicional $0.02/mo por MRU sobre 50,000 sigue sin resolverse para aplicaciones de alto volumen. El precio de 1 SSO conexión por cuenta (no por app) puede requerir conexiones adicionales para organizaciones con múltiples dominios SSO, cada una costando $75/mo adicional. El aumento de precio de Directory Sync de $75/mo a potencialmente mayores tasas después del 1 de enero de 2027 crea incertidumbre para planificación a largo plazo. La disponibilidad y precio de SMS Authentication no están completamente especificado, dejando incertidumbre de costo para aplicaciones con alto volumen de SMS. Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.