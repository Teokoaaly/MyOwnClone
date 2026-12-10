---
id: 2026-1106-auth0-plan-overview-table
type: atom
certainty: solid
sources: [sources/2026-11-06-auth0-pricing.md]
links: ["[[2026-1101-auth0-precios-por-mau-no-por-evento]]", "[[2026-1105-auth0-render-completo-identico-por-sexta-captura-consecutiva]]"]
---

## Claim
El render reducido 2026-11-06 presenta una tabla resumida de **planes de pricing** con cuatro filas (Free, Essentials, Professional, Enterprise) y tres columnas clave: **Plan**, **B2C Starting Price**, **B2B Starting Price**, **MAUs at Starting Price**. Los precios son: Free $0/month (ambos usocases), Essentials $35/mes B2C / $150/mes B2B, Professional $240/mes B2C / $800/mes B2B, Enterprise Contact us (ambos). Los MAU en el escalón inicial son: Free up to 25,000, Essentials 500 MAUs, Professional 500 MAUs, Enterprise custom.

## Why It Matters
Esta tabla resumida en el render 11-06 proporciona una **visión de alto nivel rápida** de la estructura de pricing de Auth0, en contraste con el feature matrix detallado de los renders completos. Para el vault, esto sirve como **punto de referencia de precios base** que puede consultarse independientemente del feature matrix, siempre que el usuario note la distinción B2C vs B2B. La tabla también reafirma el patrón de pricing en dos ejes (plan × use case) que el vault ya documenta en [[2026-1104-auth0-enterprise-mfa-incluido-en-b2c-essentials-pero-addon-en-b2b]] y [[2026-1101-auth0-b2b-essentials-escala-por-mau]], y sirve como referencia rápida para cálculos de costo inicial antes de consultar add-ons o features específicas.

## [FRICTION]
> La tabla 11-06 muestra precios de entry ($35/$150/$240/$800) que coinciden con los registers en [[2026-1104-auth0-enterprise-mfa-incluido-en-b2c-essentials-pero-addon-en-b2b]] y [[2026-1101-auth0-b2b-essentials-escala-por-mau]]. No hay contradicción directa. Sin embargo, la tabla omite la salvedad de que **Enterprise MFA es un add-on de $100/mes en Essentials B2B** (ver [[2026-1104-auth0-enterprise-mfa-incluido-en-b2c-essentials-pero-addon-en-b2b]]), por lo que el costo "de verdad" de entry B2B Essentials con MFA es $250/mes, no $150. Este átomo no resuelve la fricción pero la documenta: la tabla de entry prices es necesariamente incompleta sin consultar la sección de add-ons.