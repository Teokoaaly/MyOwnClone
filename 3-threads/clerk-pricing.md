# Clerk — Precios y planes de autenticación

*Last updated: 2026-11-30*

## Overview

Clerk ofrece 4 niveles de plan (Hobby, Pro, Business, Enterprise) con add-ons opcionales (Billing, Administration, B2B Authentication, Protect, Price breakdown). El plan Hobby es para uso individual o muy pequeño, Pro conecta entre uso hobbyist y despliegue en equipo, Business y Enterprise añaden características empresariales. 9 fricciones detectadas en los nuevos átomos cruzan la descripción del plan con la tabla de precios. Todos los átomos son creación pura — ningún átomo previo modificado, ninguno borrado, ninguno [RETIRED].

## Key Ideas

- **Planos de precio**: Hobby (gratis, hasta cierto límite), Pro ($20/mo anual o $25/mo mensual), Business (precio bajo consulta), Enterprise (precio bajo consulta). Todos los planes incluyen features básicas de autenticación (email/password, magic links, MFA).

- **Pro plan**: Incluye todo en Hobby más: 50.000 MRU incluidas por app, MRU adicional a $0.02/cada una con descuentos por volumen, 1 conexión SSO incluida a $75/mo adicional con descuentos desde enero 1, 2027, eliminación de branding Clerk, MFA, satélite domains, custom session lifetime, application logs con 7-day retention, SMS Authentication disponible (aunque no incluye créditos ni pricing por verificación en la descripción base).

- **Add-ons**: Billing (0.7% del volumen de facturación; Stripe integración 2.9% + $0.30 por transacción), Administration (gratuito en todos los planes, 5 impersonaciones/mes; Enhanced a $100/mo o $85/mo anuales para impersonaciones ilimitadas), B2B Authentication (gratuito en todos los planes, 100 MRO por app, hasta 20 miembros por organización con roles Admin & Member, permisos personalizados, invitaciones, enlaces de organización), Protect (add-on de rate-based pricing, presumably para verificación por SMS a un costo no especificado en la descripción).

- **Fricciones de pricing**: SMS Authentication disponible pero no incluye créditos ni pricing por verificación en la descripción base, dejando incertidumbre si está incluido gratis o es metered como la tarifa del add-on Protect basada en rate. El comparison de billing dice "0.7% de Clerk vs 2.9% + $0.30 de Stripe", pero no aclara si el 0.7% es encima de las fees de Stripe o en su lugar, afectando cálculos de costo para aplicaciones que usan Stripe como procesador de pagos. El add-on Enhanced a "$100/mo o $85/mo anuales" para impersonaciones ilimitadas crea fricción: ¿a qué volumen de impersonaciones por mes es el add-on más rentable que comprar packs adicionales de 5 impersonaciones? El pricing no revela tarifas de sobretiempo. Los límites de M2M tokens son ambiguos. El description del plan vs tabla de precios tiene discrepancias. El umbral de efectividad de costes de add-on no está definido. La fee de billing es ambigua (¿sobre o en lugar de Stripe?). La duplicación de tiers MRU no está clara.

- **B2B Authentication**: Habilita patrones SaaS multi-tenant. El free tier cubre gestión básica de organizaciones. El add-on Enhanced soporta organizaciones grandes con miembros ilimitados e integración avanzada de directorio.

## Open Questions

- SMS Authentication: ¿incluido gratis o metered? La descripción dice "available" pero no especifica pricing ni créditos. ¿Es por verificación? ¿Hay un costo por llamada?

- Enhanced impersonations threshold: ¿A partir de cuántas impersonaciones por mes el add-on Enhanced a "$100/mo o $85/mo anuales" se vuelve más rentable que packs adicionales de 5 impersonaciones? La hoja de precios no revela tarifas de sobretiempo.

- Billing fee: ¿El 0.7% de Clerk está encima de las fees de Stripe (2.9% + $0.30) o en su lugar? Afecta cálculos de costo para aplicaciones que usan Stripe.

- M2M token limits: ¿Cuántos tokens por organización? ¿Hay límites por aplicación? ¿Los límites varían por plan?

- Plan description vs table discrepancies: ¿Dónde exactamente están las discrepancias entre la narrativa del plan y la tabla de características? Se requieren 11 fricciones para juzgar.

- MRU tier duplication: ¿Hay duplicación en la definición de Unidades de Retención Mensual entre la descripción y la tabla?

- Annual credits / Slack benefits: ¿Los créditos anuales incluyen canal Slack? ¿Los beneficios varían entre Hobby, Pro, Business, Enterprise?

- ¿A qué volumen de impersonaciones el add-on Enhanced se vuelve rentable vs los 5 impersonaciones/mes gratuitos del add-on Administration?

- ¿Los créditos anuales están disponibles en todos los planes o solo en Pro y superiores?

## 2026-11-29 Capture Processing
- Atomic note created: `2026-1129-clerk-precios-sin-cambios.md` in `2-atoms/`
- Source: `sources/2026-11-29-clerk-pricing.md` (full render capture processed during refinery run at 03:00 UTC on 2026-11-30)
- Capture moved to `0-raw/archive/2026-11-29-clerk-pricing.md`

## Key Ideas (updated)
- **Planos de precio**: Hobby (gratis, hasta cierto límite), Pro ($20/mo anual o $25/mo mensual), Business (precio bajo consulta), Enterprise (precio bajo consulta). Todos los planes incluyen features básicas de autenticación (email/password, magic links, MFA).
- **Pro plan**: Incluye todo en Hobby más: 50.000 MRU incluidas por app, MRU adicional a $0.02/cada una con descuentos por volumen, 1 conexión SSO incluida a $75/mo adicional con descuentos desde enero 1, 2027, eliminación de branding Clerk, MFA, satélite domains, custom session lifetime, application logs con 7-day retention, SMS Authentication disponible (aunque no incluye créditos ni pricing por verificación en la descripción base).
- **Add-ons**: Billing (0.7% del volumen de facturación; Stripe integración 2.9% + $0.30 por transacción), Administration (gratuito en todos los planes, 5 impersonaciones/mes; Enhanced a $100/mo o $85/mo anuales para impersonaciones ilimitadas), B2B Authentication (gratuito en todos los planes, 100 MRO por app, hasta 20 miembros por organización con roles Admin & Member, permisos personalizados, invitaciones, enlaces de organización), Protect (add-on de rate-based pricing, presumably para verificación por SMS a un costo no especificado en la descripción). Actualizado con nuevos átomos del 11-29 sobre estabilidad de precios.
- **Fricciones del lote 3 (Clerk, Cloudflare, Deepgram)**: 16 fricasiones identificadas en el reporte de refinery del 30-11-2026, incluyendo contradicciones entre la tarifa y la matriz de features en Security Center y SSO/Directory Sync, y la estabilidad de bytes en 6 capturas consecutivas que requiere juicio humano.

## 2026-12-01 Capture Processing
- Atomic note created: `2026-12-01-clerk-sms-pricing.md` in `2-atoms/`
- Source: `sources/2026-12-01-clerk-pricing.md` (full render capture processed during refinery run at 03:00 UTC on 2026-12-02)
- Capture moved to `0-raw/archive/2026-12-01-clerk-pricing.md`
- **New friction**: SMS Authentication pricing at $0.01/SMS (US/CAN) introduced in the 12-01 capture, available on Pro and Business plans. The relationship between Protect pricing and SMS metering is not explicitly documented, leaving open whether SMS is a separately metered feature or bundled somewhere in the Protect add-on. Compare with `2026-11-30-clerk-protect-brute-force` which documents Protect pricing but omits SMS.

## Last updated: 2026-12-02
- **Nuevas fricciones 2026-12-10**: 6 nuevos átomos del 10 de diciembre de 2026 documentan Clerk pricing: clerk-admin-addon, clerk-b2b-auth-addon, clerk-billing, clerk-business-plan, clerk-enterprise, clerk-hobby-free, clerk-pro-plan, clerk-protect-addon, clerk-startup-discounts. Los átomos documentan la estructura de pricing con el plan Pro a $20/mes anual, planes volume discounts para SSO y Directory Sync conexiones, y MFA/SMS authentication features. El fricción persistente del costo adicional $0.02/mo por MRU sobre 50,000 sigue sin resolverse para aplicaciones de alto volumen. El precio de 1 SSO conexión por cuenta (no por app) puede requerir conexiones adicionales para organizaciones con múltiples dominios SSO, cada una costando $75/mo adicional. El aumento de precio de Directory Sync de $75/mo a potencialmente mayores tasas después del 1 de enero de 2027 crea incertidumbre para planificación a largo plazo. La disponibilidad y precio de SMS Authentication no están completamente especificado, dejando incertidumbre de costo para aplicaciones con alto volumen de SMS. Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.
- **Actualización 2026-12-10**: 6 átomos del 10-12-2026 consolidan la estructura de pricing de Clerk con fricciones de SMS authentication, volume discounts para SSO, y Directory Sync price increases. Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.