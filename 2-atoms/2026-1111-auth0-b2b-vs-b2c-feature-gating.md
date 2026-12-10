---
id: 2026-1111-auth0-b2b-vs-b2c-feature-gating
type: atom
certainty: solid
sources: [sources/2026-11-11-auth0-pricing.md]
links: ["[[2026-1111-auth0-plan-free-25000-mau-sin-tarjeta]]", "[[2026-1111-auth0-plan-essentials-35-mes]]"]
---

## Claim
En Auth0, las funcionalidades **Self-Service SSO**, **Inbound SCIM** y **Enterprise Connections** están **incluidas en el plan Free** pero condicionadas al modo **B2B** al escalar. En las columnas B2C de Essentials y Professional, estas features aparecen como "Not available", mientras que en B2B aparecen como "3 + ADD-ON" / "5 + ADD-ON". La nota al pie de cada tarjeta de plan dice explícitamente: "Upgrade to B2B to continue using EC, Self-Service SSO, and SCIM".

## Why It Matters
Este mecanismo de gating crea una discontinuidad en la experiencia del usuario: el plan Free tiene SSO y SCIM, pero tan pronto como se paga (Essentials $35/mes), pierden disponibilidad en B2C y solo regresan al cambiar al modo B2B (Essentials B2B = $150/mes vs $35/mes B2C). Para equipos que necesitan SSO/SCIM sin migrar a B2B completo, esto representa un cambio de arquitectura y precio significativo.

## Nota de verificación
Lectura literal del feature matrix y las notas al pie de las tarjetas de plan en `sources/2026-11-11-auth0-pricing.md`. El texto "¹ Upgrade to B2B to continue using EC, Self-Service SSO, and SCIM" aparece tanto en la tarjeta Essentials como en la Professional.