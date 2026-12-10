---
id: 2026-1107-auth0-essentials-plan-b2upgrade-note
type: atom
certainty: solid
sources: [sources/2026-11-07-auth0-pricing.md]
links: ["[[2026-1101-auth0-plan-free-25000-mau-sin-tarjeta]]", "[[2026-1103-auth0-organizaciones-5-en-free-y-10-en-essentials]]", "[[2026-1105-auth0-la-nota-upgrade-to-b2b-solo-aparece-en-los-renders-reducidos]]"]
---

## Claim

El plan Essentials de Auth0 cuesta **$35/mes** y está dirigido a proyectos con mayores demandas de producción. Incluye todo lo del plan Free, más: límites superiores de Auth, API y features; Multi-Factor Authentication Pro; Control de acceso basado en roles por organización; 10 organizaciones (el modelo de cómo modelamos tus clientes); flujo de audit logs de Auth0 a Datadog, Splunk, AWS, Azure, etc.; entornos de producción y desarrollo separados; y soporte estándar. **Nota al pie: "¹ Upgrade to B2B to continue using EC, Self-Service SSO, and SCIM."**

## Why It Matters

El precio de $35/mes es el punto de entrada a los planes pagos de Auth0, pero la nota al pie restringe funciones críticas (Enterprise Connections, Self-Service SSO, SCIM) al modo B2B. Esto crea una fricción de descubrimiento: los usuarios que necesitan estas capacidades deben entender que no basta con pagar Essentials, sino que deben cambiar al modo B2B, lo cual tiene implicaciones de precio (Essentials B2B = $150/mes vs Essentials B2C = $35/mes) y de arquitectura.

## [FRICTION]

> La nota al pie "Upgrade to B2B to continue using EC, Self-Service SSO, and SCIM" aparece en esta captura (11-07) en el pie de la tarjeta Essentials. Cuestiona si el usuario de Essentials B2C tiene acceso a estas funciones o si el toggle de B2B es obligatorio. Esto se cruza con [[2026-1105-auth0-la-nota-upgrade-to-b2b-solo-aparece-en-los-renders-reducidos]], que encontró que la nota sólo aparece en renders reducidos (10-31, 11-03) y no en renders completos (11-01, 11-02, 11-04, 11-05). La captura del 11-07 completo debe verificarse para confirmar si la nota está presente o es un artefacto del render reducido.

## Nota de verificación

El texto del plan y el pie de página "Upgrade to B2B to continue using EC, Self-Service SSO, and SCIM" se extraen de la sección "Essentials" (líneas 33-51) de `sources/2026-11-07-auth0-pricing.md`. La relación de precio B2B vs B2C ($150 vs $35) se confirma en [[2026-1104-auth0-el-render-completo-confirma-que-35-y-240-son-b2c-y-150-800-son-b2b]].