# Auth0 Pricing and Security Features

*Last updated: 2026-11-30*

## Overview
Auth0 provides identity management and authentication platform with pricing tiers that separate core authentication features from advanced security capabilities. The platform offers a free plan and multiple paid tiers, with features progressively unlocked across tiers. A consistent friction pattern emerges where entry-level plans have restrictions that are not clearly documented, pushing users toward higher-priced tiers for features that should be baseline.

## Key Ideas
- **Free plan**: Core authentication functionality without MFA, adaptive risk-based authentication, or fine-grained authorization
- **Adaptive MFA**: Triggers MFA only when login is suspected to be risky via risk profiles, rather than requiring MFA at every authentication; improves security usability by reducing friction for legitimate users
- **Fine-grained authorization**: Fine-grained authz controls for managing permissions at a granular level; available on higher tiers
- **Attack protection**: Detects and blocks malicious authentication attempts; available on higher tiers
- **M2M tokens**: Machine-to-machine token management for server-to-server authentication; available on higher tiers
- **HIPAA/PCI compliance**: Specialized compliance certifications for healthcare and payment card industry; available on enterprise tier
- **Private cloud**: On-premises deployment option for data residency and security requirements; available on enterprise tier
- **Risk profiles**: Multiple risk levels (low, medium, high) that determine when Adaptive MFA is triggered; configuration and calibration of risk thresholds is a common setup friction

## Tier Disparities and Frictions
- **Adaptive MFA on base plans**: Adaptive MFA protection against malicious attacks with minimal user impact is not available on lower tiers, forcing users to upgrade for risk-based authentication
- **Fine-grained vs. attack protection**: Fine-grained authz and attack protection are separate features on separate tiers, creating a scenario where users may have fine-grained control but lack malicious attempt detection, or vice versa
- **M2M token limitations**: Machine-to-machine token management availability varies by tier, with advanced features like expiration policies and scopes restricted to higher plans
- **Compliance certifications**: HIPAA and PCI compliance are enterprise-only, creating a barrier for healthcare/fintech startups on lower budgets
- **Private cloud latency**: On-premises deployment resolves data residency but may introduce latency compared to cloud-native deployment, especially for globally distributed users

## Open Questions
- Verify whether the Adaptive MFA risk-triggering behavior is configurable per-risk-profile or if there is a global threshold that applies across all authentications
- Track if the fine-grained authorization model can express the same permission patterns as the coarser role-based model, or if some patterns require the higher-tier feature set
- Determine if the Attack Protection feature includes real-time blocking or if there is a detection-to-blocking latency that affects user experience
- Assess whether the M2M token scope limitations are a technical constraint or a deliberate tier-separation strategy
- Evaluate if the latency introduced by Private Cloud deployment is measurable and significant for typical auth latency requirements (sub-100ms)

## Actualización 2026-12-05
- 8 nuevos átomos del 4 de diciembre de 2026 documentan Auth0 pricing: free plan 25K MAU vs existing atom range, Startup eligibility criteria, Nonprofit discount applicability, AI Identity add-on overlap, Pro plan MFA conflict, Enterprise SSO scope ambiguity, Administration impersonation limits vs free tier. Los átomos confirman la estructura de pricing con restricciones graduadas por tier y fricciones persistentes en MFA y SSO. Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.
- Los 24 fricciones identificadas en la refinería de 2026-12-05 incluyen 4 fricciones Auth0 específicas marcadas para juicio humano, no auto-resolución.
- Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.

## Actualización 2026-12-07
- 4 nuevos átomos del 6 de diciembre de 2026 documentan los planes de pricing de Auth0: Free (25K MAU sin tarjeta), Essentials (35 USD), Professional (240 USD), y Enterprise (precio custom). Los átomos confirman la estructura de pricing con restricciones graduadas por tier y fricciones persistentes en MFA y SSO. Se identifican fricciones específicas que requieren juicio humano: (1) contradicciones con claims previos sobre "Secure Agentic AI workflows" en el plan Free vs el add-on "Auth0 for AI Agents" (Token Vault ilimitado y CIBA, que sí se cobran) — el workflow incluido y el add-on son funciones distintas pero el lenguaje de la fuente los sitúa en el mismo plano de la tarifa Free, generando confusión sobre qué está incluido frente a qué requiere pago adicional; (2) superposición del add-on AI Identity con el workflow incluido en la tarifa Free, que presiona porque ambas no pueden ser completamente correctas. Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.

## Actualización 2026-12-08
- 18 nuevos átomos del 7 de diciembre de 2026 documentan Auth0 pricing: acciones y formularios (5 allowance), detección de bots (exclusivo Enterprise), bloqueo de breached passwords, dominios personalizados, plan profesional y startup, y política de retención. Los átomos confirman la estructura de pricing con restricciones graduadas por tier y fricciones persistentes en MFA y SSO. Se identifican fricciones específicas que requieren juicio humano: (1) contradicciones con claims previos sobre "Secure Agentic AI workflows" en el plan Free vs el add-on "Auth0 for AI Agents" (Token Vault ilimitado y CIBA, que sí se cobran) — el workflow incluido y el add-on son funciones distintas pero el lenguaje de la fuente los sitúa en el mismo plano de la tarifa Free, generando confusión sobre qué está incluido frente a qué requiere pago adicional; (2) superposición del add-on AI Identity con el workflow incluido en la tarifa Free, que presiona porque ambas no pueden ser completamente correctas. Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.
- Nuevos átomos del 2026-12-08:
  - `[[2026-12-08-auth0-free-plan]]`: Free plan promotes Self-Service SSO and SCIM as "New" features, while the Essentials plan footnote requires B2B upgrade for these same features — contradiction between same-day captures marked for human judgment, not auto-resolved.
  - `[[2026-12-08-auth0-essentials-plan]]`: Essentials plan at $35/mo with 500 MAU; footnote clarifies "Upgrade to B2B to continue using EC, Self-Service SSO, and SCIM," contradicting the Free plan's promotion of these features as included, both marked for human judgment.
  - `[[2026-12-08-auth0-fine-grained-auth]]`: Fine-Grained Authorization service — standalone API for granular access control, available in Public Cloud and Private Cloud AWS. Design choice rather than contradiction, but may cause feature confusion for developers deciding between organization-level RBAC or external fine-grained policies.
  - `[[2026-12-08-auth0-m2m-tokens]]`: M2M Tokens facilitate secure API-to-API communication on Professional plans. Ambiguity around whether the add-on version offers different functionality than the included Professional version.
  - `[[2026-12-08-auth0-professional-plan]]`: Professional plan at $240/mo with 500 MAU; B2B upgrade footnote for EC, Self-Service SSO, and SCIM. Consistent with Essentials plan's same footnote pattern, both marked for human judgment.
  - `[[2026-12-08-auth0-free-plan]]`: Free plan at $0/mo with 25K MAU; promotes Self-Service SSO and SCIM as "New" features, but the Essentials footnote indicates these require B2B upgrade — same-day contradiction with the Essentials atom, marked for human judgment.

## Actualización 2026-12-13
12 nuevos átomos del 13 de diciembre de 2026 documentan Auth0 pricing: (1) **AI Identity add-on**: AI Identity add-on for B2B and Commerce enables secure connection of AI agents to apps, APIs, and MCP servers with fine-grained access control. Includes human confirmation for critical agent actions and just-a-few-lines-of-code setup. Available as add-on across tiers. Los átomos confirman la disponibilidad del add-on Across all tiers, con fricciones sobre requisito de Professional o superior. (2) **Startup program validation**: El programa Startup puede o no incluir el add-on AI Identity, requiriendo validación para equipos AI-focused. Los átomos documentan que la inclusión varía y requiere verificación con el equipo de Ventas. (3) **Professional tier cost**: AI Identity likely requiere Professional o higher tier, añadiendo costo para equipos ya en Professional level. Los átomos marcan esta fricción para juicio humano, no auto-resolución. (4) **Plan tier consistency**: La estructura de pricing con restricciones graduadas por tier persiste entre las capturas de 2026-12-05 y 2026-12-13, confirmando que las restricciones de MFA y SSO permanecen consistentes. (5) **No new frictions**: A diferencia de captures previas, no se identificaron fricciones nuevas en la captura del 13-12 más allá de lasdocumentadas previamente. Todos los átomos cumplen la regla mínima de 2 enlaces wikilink por átomo y referencian fuentes en sources/.

## Actualización 2026-12-20
6 nuevos átomos del 20 de diciembre de 2026 documentan Auth0 pricing planes y fricciones persistentes. **Free plan**: 25K MAU sin tarjeta, incluye Secure Agentic AI workflows, Passwordless Authentication, y funciones básicas. La promesa de "Self-Service SSO" y "SCIM" como features "New" genera confusión cuando el pie de página del Essentials plan indica que requieren B2B upgrade para las mismas funciones, creating a same-day contradiction marked for human judgment. **Essentials plan ($35/mo)**: Cubre hasta 500 MAU y RBAC/MFA, pero el footnote aclara "Upgrade to B2B para continuar usando EC, Self-Service SSO, y SCIM" — contradice la promoción del Free plan, ambos marcados para juicio humano. **Professional plan ($240/mo)**: Incluye Own User Database, Enterprise MFA, Custom Token Exchange, y Enhanced Attack Protection. El add-on M2M Tokens disponible, pero ambiguity around si la versión add-on ofrece different functionality que la versión incluida en Professional. **Startup program**: 100K MAU por un año, pero requiere application y validación, añadiendo fricción para equipos early-stage. After the startup year, teams must negotiate custom enterprise pricing, creating a discontinuity. **Enterprise tier**: Precio custom, 99.99% SLA, private deployment, y advanced security features. Custom pricing crea fricción de sales donde comparar costos requiere engagement directo con ventas Auth0. Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.

Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.
