# Clerk Pricing and Authentication Features

*Last updated: 2026-11-30*

## Overview
Clerk provides authentication and user management with a pricing structure that separates core authentication from advanced security and administrative features. The platform offers a free plan and multiple paid tiers, with a consistent friction pattern where entry-level plans have restrictions that are not clearly documented, similar to the industry pattern observed across other authentication platforms.

## Key Ideas
- **Free plan**: Core authentication functionality without adaptive MFA, fine-grained authorization, or advanced security features
- **Adaptive MFA**: Triggers MFA only when a login is suspected to be risky via different risk profiles, rather than requiring MFA at every authentication; improves security usability by reducing friction for legitimate users
- **Fine-grained authorization**: Fine-grained authz controls for managing permissions at a granular level; available on higher tiers
- **M2M tokens**: Machine-to-machine token management for server-to-server authentication; available on higher tiers
- **Retention periods**: Configurable data retention policies for user data; available on higher tiers
- **SMS pricing**: Per-SMS cost varies by region and volume; important for cost prediction in user communication workflows
- **Social connections**: OAuth integration with social identity providers; available on higher tiers
- **Mru volume discounts**: Monthly recurring usage volume discounts available for higher-tier plans; pricing based on expected consumption

## Pricing Structure
- **Free plan**: Limited feature set; includes core authentication but omits adaptive security and administrative features
- **Pro plan**: Unlocks adaptive MFA, fine-grained authorization, and advanced security features; most popular tier for growing applications
- **Enterprise plan**: Custom pricing, dedicated support, and all features including retention policies, social connections, and M2M token management; volume discounts available
- **Mru volume discounts**: Monthly Recurring Usage discounts applied automatically based on projected consumption; important for cost predictability at scale

## Tier Disparities and Frictions
- **Adaptive MFA on base plans**: Adaptive MFA protection is not available on lower tiers, forcing users to upgrade for risk-based authentication that improves security usability
- **Fine-grained vs. attack protection**: Fine-grained authz and attack protection features are separate on separate tiers, creating scenarios where users have control without detection, or detection without granular control
- **M2M token limitations**: Machine-to-machine token management availability varies by tier, with advanced features like expiration policies and scopes restricted to higher plans
- **Retention period configuration**: Data retention policies are higher-tier feature; early-stage startups on free/pro plans may not have configurable retention and default settings may not match compliance requirements
- **SMS pricing transparency**: Per-SMS cost varies by region and volume tier; unclear whether published rates include carrier fees or represent net cost, creating uncertainty in cost projection
- **Social connections availability**: OAuth social provider integration is restricted to higher tiers, potentially requiring third-party authentication for applications on lower plans

## Open Questions
- Verify whether the Adaptive MFA risk profiles are configurable per-application or if there is a global threshold that applies across all authenticated applications
- Track if the fine-grained authorization model can express the same permission patterns as the coarser role-based model, or if some patterns require the higher-tier feature set
- Determine if the SMS pricing published rates include all carrier surcharges or if additional fees apply for international messaging or high-volume sends
- Assess whether the M2M token expiration policies are configurable per-token or if there is a global minimum/maximum that applies across all tokens
- Evaluate if the social connections feature, once configured, remains available if the plan is downgraded or if connector access is revoked

## Actualización 2026-12-05
- 7 nuevos átomos del 4 de diciembre de 2026 documentan Clerk pricing: clerk-admin-addon, clerk-b2b-auth-addon, clerk-billing, clerk-business-plan, clerk-enterprise, clerk-hobby-free, clerk-pro-plan, clerk-protect-addon, clerk-startup-discounts. Los átomos documentan la estructura de pricing con el plan Pro a $20/mes anual, planes volume discounts para SSO y Directory Sync conexiones, y MFA/SMS authentication features. El fricción persistente del costo adicional $0.02/mo por MRU sobre 50,000 sigue sin resolverse para aplicaciones de alto volumen. El precio de 1 SSO conexión por cuenta (no por app) puede requerir conexiones adicionales para organizaciones con múltiples dominios SSO, cada una costando $75/mo adicional. El aumento de precio de Directory Sync de $75/mo a potencialmente mayores tasas después del 1 de enero de 2027 crea incertidumbre para planificación a largo plazo. La disponibilidad y precio de SMS Authentication no están completamente especificado, dejando incertidumbre de costo para aplicaciones con alto volumen de SMS. Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.
- Los 24 fricciones identificadas en la refinería de 2026-12-05 incluyen 3 fricciones Clerk específicas marcadas para juicio humano, no auto-resolución.
- Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.

## Actualización 2026-12-07
- 5 nuevos átomos del 6 de diciembre de 2026 documentan Clerk pricing: clerk-pricing-plans, clerk-mru-billing, clerk-mru-overages, clerk-auth0-comparison, clerk-addons-directory-sms. Los átomos documentan la estructura de pricing con el plan Pro a $20/mes anual, planes volume discounts para SSO y Directory Sync conexiones, y MFA/SMS authentication features. El fricción persistente del costo adicional $0.02/mo por MRU sobre 50,000 sigue sin resolverse para aplicaciones de alto volumen. El precio de 1 SSO conexión por cuenta (no por app) puede requerir conexiones adicionales para organizaciones con múltiples dominios SSO, cada una costando $75/mo adicional. El aumento de precio de Directory Sync de $75/mo a potencialmente mayores tasas después del 1 de enero de 2027 crea incertidumbre para planificación a largo plazo. La disponibilidad y precio de SMS Authentication no están completamente especificado, dejando incertidumbre de costo para aplicaciones con alto volumen de SMS. Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.

## Actualización 2026-12-08
- 6 nuevos átomos del 7 de diciembre de 2026 documentan Clerk pricing: clerk-pricing-plans, clerk-mru-billing, clerk-mru-overages, clerk-auth0-comparison, clerk-addons-directory-sms, y un nuevo átomo sobre SMS authentication availability. Los átomos documentan la estructura de pricing con el plan Pro a $20/mes anual, planes volume discounts para SSO y Directory Sync conexiones, y MFA/SMS authentication features. El fricción persistente del costo adicional $0.02/mo por MRU sobre 50,000 sigue sin resolverse para aplicaciones de alto volumen. El precio de 1 SSO conexión por cuenta (no por app) puede requerir conexiones adicionales para organizaciones con múltiples dominios SSO, cada una costando $75/mo adicional. El aumento de precio de Directory Sync de $75/mo a potencialmente mayores tasas después del 1 de enero de 2027 crea incertidumbre para planificación a largo plazo. La disponibilidad y precio de SMS Authentication no están completamente especificado, dejando incertidumbre de costo para aplicaciones con alto volumen de SMS. Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.
## Actualización 2026-12-03
- 9 átomos de Clerk creados a partir de la captura 2026-12-02: clerk-admin-addon, clerk-b2b-auth-addon, clerk-billing, clerk-business-plan, clerk-enterprise, clerk-hobby-free, clerk-pro-plan, clerk-protect-addon, clerk-startup-discounts. Los átomos documentan la estructura de pricing con el plan Pro a $20/mes anual, planes volume discounts para SSO y Directory Sync conexiones, y MFA/SMS authentication features. El fricción persistente del costo adicional $0.02/mo por MRU sobre 50,000 sigue sin resolverse para aplicaciones de alto volumen. El precio de 1 SSO conexión por cuenta (no por app) puede requerir conexiones adicionales para organizaciones con múltiples dominios SSO, cada una costando $75/mo adicional. El aumento de precio de Directory Sync de $75/mo a potencialmente mayores tasas después del 1 de enero de 2027 crea incertidumbre para planificación a largo plazo. La disponibilidad y precio de SMS Authentication no están completamente especificado, dejando incertidumbre de costo para aplicaciones con alto volumen de SMS. Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.