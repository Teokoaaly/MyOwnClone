---
id: 2026-12-06-auth0-essentials-35usd
type: atom
certainty: solid
sources: [0-raw/archive/2026-12-06-auth0-com-f3a35e92f884597b-cache.md]
links: ["[[2026-11-30-auth0-essentials]]", "[[2026-1101-auth0-sso-scim-en-free-pero-no-en-essentials-b2c]]"]
---

## Claim

The Auth0 Essentials plan costs $35/month and supports up to 500 monthly active users, providing everything in the Free plan plus Higher Auth, API limits, and Feature limits, Pro Multi-Factor Authentication, Role-based Access Control Per Organization, 10 Organizations, Stream Auth0 Audit Logs to Datadog/Splunk/AWS/Azure, Separate Production & Development Environments, and Standard Support. A footnote warns: "Upgrade to B2B to continue using EC, Self-Service SSO, and SCIM."

## Why It Matters

Essentials bridges the gap between Free and Professional for projects with higher production demands that exceed Free's 25,000 MAU cap but don't yet need Enterprise pricing. However, the B2B upgrade footnote creates a gating constraint: Self-Service SSO and SCIM — present in Free — become accessible only upon B2B migration, which starts at $150/month. This means a B2C project upgrading from Free to Essentials loses Self-Service SSO and SCIM unless it also switches to B2B billing at a higher price point.

## [FRICTION]

> [[2026-1101-auth0-sso-scim-en-free-pero-no-en-essentials-b2c]] (escrita hace semanas) documenta que en la columna B2C de Essentials, Self-Service SSO figura como "Not available" y Enterprise Connections como "Not available", mientras que en B2B Essentials estos sí aparecen (3 y 5 conexiones respectivamente). La captura del 2026-12-06 muestra el mismo patrón: la tarjeta Essentials tiene el pie de página "Upgrade to B2B" pero el feature matrix B2C lo etiqueta como no disponible. Ambas lecturas pueden ser ciertas simultáneamente: el pie de página se refiere al requisito de B2B para desbloquear esas features, mientras que el matrix refleja el estado B2C. No se puede determinar desde el texto actual si Auth0 está promocionando features en Free que exigen B2B para su funcionamiento pleno, o si el matrix B2C es el estado definitivo.

[[2026-1103-auth0-organizaciones-5-en-free-y-10-en-essentials]]