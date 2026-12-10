---
id: 2026-1110-auth0-adaptive-mfa
type: atom
certainty: solid
sources: [sources/2026-11-10-auth0-pricing.md]
links: ["[[2026-1101-auth0-b2b-essentials-escala-por-mau]]", "[[2026-1104-auth0-el-render-completo-confirma-que-35-y-240-son-b2c-y-150-800-son-b2b]]"]
---
## Claim

Auth0 incluye **Adaptive MFA** como add-on enterprise: diseñado para proteger contra ataques maliciosos con impacto mínimo en los usuarios, trigger solo cuando un login es sospechoso mediante diferentes perfiles de riesgo.

## Why It Matters

A diferencia del MFA pro incluido en el plan Essentials y Professional, el Adaptive MFA es un add-on que evalúa el riesgo en tiempo real y solo exige autenticación adicional cuando el login es sospechoso. Esto permite equilibrar seguridad y usabilidad: los usuarios con logins de bajo riesgo evitan la fricción de MFA, mientras que los riesgosos pasan el checkpoint. Para el vault, esto distingue dos mecanismos de seguridad de Auth0 que a menudo se confunden: el MFA Pro (cost $100/mes en Essentials, included in Professional) versus el Adaptive MFA (add-on con evaluación de riesgo condicional).

## Nota de verificación

El texto se extrae de la sección "Adaptive MFA" (línea 97-99) de `sources/2026-11-10-auth0-pricing.md`. La distinción entre MFA Pro y Adaptive MFA no estaba documentada como átomo separado hasta esta captura.