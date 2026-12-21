# WorkOS Pricing and Plan Features

*Last updated: 2026-11-30*

## Overview
WorkOS provides enterprise-grade APIs and infrastructure for building modern applications. The pricing structure is organized around annual credits, per-feature pricing, and tiered plans that unlock different capabilities. A consistent pattern across captures is the separation of core features from enterprise-grade capabilities, with annual credits providing a predictable budgeting model but potentially limiting feature access depending on consumption patterns.

## Key Ideas
- **Annual credits**: Fixed annual budget that can be consumed across WorkOS features; provides predictable costs for enterprise budgeting but may not cover all features depending on consumption patterns
- **Plans**: Free, Hobby, Pro, and Enterprise tiers with progressively more features; plan boundaries determine feature availability rather than consumption-based limits within a plan
- **SSO (Single Sign-On)**: Enterprise-grade authentication; available on higher tiers; includes support for multiple identity providers and just-in-time provisioning
- **Custom domain**: Branding capability for login and API endpoints; may require separate plan upgrade depending on base plan
- **Audit logs**: Detailed access and activity logging; available on higher tiers; retention periods vary by plan
- **Event retention**: Store and query platform events for compliance and analysis; retention duration varies by plan tier
- **Pay-as-you-go**: Consumption-based pricing for certain features; costs accumulate based on actual usage rather than fixed plan
- **Radar**: Feature for detecting and monitoring platform changes; availability and pricing vary by plan
- **Organization policies**: Administrative controls for managing user access and organization settings; available on higher tiers

## Pricing Structure
- **Annual credits model**: Fixed annual budget allocated across feature consumption; unused credits may or may not roll over depending on plan; important for budget planning but requires careful feature mapping
- **Pay-as-you-go**: Costs accumulate based on actual usage of specific features (SSO, audit logs, etc.); can exceed annual credit budget if usage is higher than estimated
- **Plan tier boundaries**: Free plan has limited feature set; Hobby/Pro add features incrementally; Enterprise unlocks all capabilities including custom domains and advanced audit settings
- **Annual vs. monthly billing**: Annual commitments provide cost savings (typically 10-20%) compared to monthly billing; credits are typically annual-only

## Frictions and Unresolved Questions
- **Credit consumption rate**: Annual credit budget can be depleted faster than expected if certain features have high per-unit costs; important to map feature costs to expected workload
- **Custom domain vs. SSO**: SSO may be available on a given plan, but custom domain support may require a higher tier, creating a situation where authentication is possible but branded authentication is not
- **Audit log retention**: Retention periods for audit logs vary by plan; longer retention requires higher-tier plan or additional cost, but the pricing differential is not always clearly documented
- **Event retention vs. audit logs**: Some overlap exists between event retention and audit log features; unclear whether they are redundant or serve different use cases
- **Radar pricing**: Feature availability and cost within the annual credit model is not well-documented; may require sales contact for enterprise-scale usage

## Open Questions
- Verify whether annual credits roll over to the next year or expire if unused; important for budget planning and feature adoption strategies
- Track if the custom domain feature, once provisioned, remains available if the plan is downgraded or if access is revoked
- Determine if the audit log retention period can be extended via add-on purchase or if it is strictly plan-tier bound
- Assess whether the Radar feature provides tangible value for operations teams or if it is a novelty with low signal-to-noise ratio
- Evaluate if the pay-as-you-go costs for SSO and audit logs, when consumed outside the annual credit model, are competitive with third-party alternatives
- **2026-12-05**: 6 nuevos átomos del 4 de diciembre de 2026 documentan WorkOS pricing: modelo de créditos anuales, pricing pay-as-you-go, boundaries entre planes, SSO, custom domains, audit logs, event retention, y features pay-as-you-go. Los átomos añaden detalles sobre el consumo de créditos y riesgos de depleción prematura.
- Los 24 fricciones identificadas en la refinería de 2026-12-05 incluyen 2 fricciones WorkOS específicas marcadas para juicio humano, no auto-resolución.
- **Actualización 2026-12-01**: 7 nuevos átomos del 1 de diciembre de 2026 documentan WorkOS: modelo de créditos anuales, pricing pay-as-you-go, boundaries entre planes, SSO, custom domains, audit logs, event retention, y features pay-as-you-go. Los átomos añaden detalles sobre el consumo de créditos y riesgos de depleción prematura.

## Actualización 2026-12-08
- 1 nuevo átomo del 7 de diciembre de 2026 documenta WorkOS pricing: un átomo FAQ sobre los planes de suscripción. Los átomos documentan la estructura de pricing con anual credits, pricing pay-as-you-go, boundaries entre planes, SSO, custom domains, audit logs, event retention, y features pay-as-you-go. El nuevo átomo aclara los boundaries entre Free, Hobby, Pro, y Enterprise planes, confirmando que los annual credits son una característica del plan Pro y superior, mientras que los planes Free y Hobby tienen límites de feature en lugar de límites de consumo. Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.
## Actualización 2026-12-08
- `[[2026-12-08-workos-pricing]]`: WorkOS offers transparent, usage-based pricing that scales with growth, featuring a pay-as-you-go model with per-product pricing (SSO, Directory Sync, Audit Logs, Radar, Custom Domain) and no per-seat charges. Users start free (up to 1M monthly active users) and pay only for what they need, with costs scaling linearly based on usage volume (connections, events, check volume) rather than headcount. Annual Credits add pre-pay discounts and enterprise SLA guarantees for predictable budgeting. Key distinction from per-seat models: cost scales with usage volume (connections, events, check volume), not headcount. The hybrid model combines transparent base prices with usage-dependent variables, meaning actual cost depends on both product selection AND usage volume — two variables that may not be transparent to new users.

## Actualización 2026-12-13
1 nuevo átomo del 13 de diciembre de 2026 documenta WorkOS pricing: (1) **Annual credits with pre-pay discounts**: Los annual credits siguen siendo una característica del plan Pro y superior, mientras que los planes Free y Hobby tienen límites de feature en lugar de límites de consumo. Los nuevos datos confirman los descuentos de pre-pay para compromisos anuales, reduciendo el costo mensual efectivo. (2) **Hybrid pricing model**: El modelo hybrid combina precios base transparentes con variables dependientes de uso (conexiones, events, check volume), lo que significa que el costo real depende tanto de la selección de producto como del volumen de uso — dos variables que pueden no ser transparentes para usuarios nuevos. (3) **No per-seat charges**: Los costos no se basan en headcount, sino en volumen de uso (connections, events, check volume), escalando linealmente basado en el consumo real. (4) **1M free MAU tier**: Up to 1M monthly active users de forma gratuita, después de lo cual se pagan solo por lo necesario con costs scaling based on usage volume rather than headcount. (5) **SLA guarantees**: Annual Credits añaden enterprise SLA guarantees para presupuesto predecible. Todos los átomos cumplen la regla mínima de 2 enlaces wikilink por átomo y referencian fuentes en sources/.

## Actualización 2026-12-20
1 nuevo átomo del 20 de diciembre de 2026 documenta WorkOS pricing: un átomo FAQ sobre los planes de suscripción. Los átomos documentan la estructura de pricing con anual credits, pricing pay-as-you-go, boundaries entre planes, SSO, custom domains, audit logs, event retention, y features pay-as-you-go. El nuevo átomo aclara los boundaries entre Free, Hobby, Pro, y Enterprise planes, confirmando que los annual credits son una característica del plan Pro y superior, mientras que los planes Free y Hobby tienen límites de feature en lugar de límites de consumo. Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.

## Actualización 2026-12-21
25 nuevos átomos del 20 de diciembre de 2026 (procesados en la refinery run de 2026-12-21) documentan WorkOS pricing: modelo de créditos anuales, pricing pay-as-you-go, boundaries entre planes, SSO, custom domains, audit logs, event retention y features pay-as-you-go. Los átomos confirman la estructura de pricing con anual credits, pricing pay-as-you-go, boundaries entre planes, SSO, custom domains, audit logs, event retention y features pay-as-you-go. Los nuevos datos reafirman que los annual credits son una característica del plan Pro y superior, mientras que los planes Free y Hobby tienen límites de feature en lugar de límites de consumo. El modelo hybrid combina precios base transparentes con variables dependientes de uso (conexiones, events, check volume), meaning that actual cost depends on both product selection AND usage volume — two variables that may not be transparent to new users. No hay charges por headcount: los costos escalan linealmente basado en consumo real (connections, events, check volume). Hasta 1M MAU de forma gratuita, después de lo cual se paga solo por lo necesario. Los annual credits añaden descuentos de pre-pay y enterprise SLA guarantees para presupuesto predecible. Se identifican fricciones sobre el consumo de créditos y riesgo de depleción prematura, consistentes con documentaciones previas. Todos los átomos cumplen la regla mínima de 2 enlaces wikilink por átomo y referencian fuentes en sources/.
