---
id: 2026-1107-auth0-professional-plan-240-mau
type: atom
certainty: solid
sources: [sources/2026-11-07-auth0-pricing.md]
links: ["[[2026-1101-auth0-plan-free-25000-mau-sin-tarjeta]]", "[[2026-1104-auth0-el-render-completo-confirma-que-35-y-240-son-b2c-y-150-800-son-b2b]]", "[[2026-1105-auth0-m2m-access-for-organizations-incluido-en-professional-b2b-y-nunca-en-b2c]]"]
---

## Claim

El plan Professional de Auth0 cuesta **$240/mes** y está dirigido a equipos y proyectos que necesitan seguridad añadida. Incluye todo lo del plan Essentials, más: uso de la base de datos de usuarios existente para logins; Multi-Factor Authentication Enterprise; Custom Token Exchange; Enhanced Attack Protection; y M2M Tokens Add-on. **Importante: las mismas cifras ($240 Professional B2C vs $800 Professional B2B) se mantienen consistentes con captures anteriores, y el precio B2B es exactamente 3,3× el B2C en el escalón de 500 MAU de entrada.**

## Why It Matters

A $240/mes, el Professional es el plan intermedio antes de Enterprise. La distinción B2B/B2C sigue aplicándose: el Professional B2C ($240) se dirige a productos de consumo, mientras que el Professional B2B ($800) añade las capacidades de multi-tenant (Organizations, SSO, Enterprise Connections). Este átomo refuerza la regla operativa de que el precio de cotizar es el de la columna B2B si el producto es multi-tenant corporativo.

## [FRICTION]

> La inclusión de M2M Tokens Add-on en Professional es una variable independiente del MAU, pero su disponibilidad está condicionada al modo B2B (ver [[2026-1105-auth0-m2m-access-for-organizations-incluido-en-professional-b2b-y-nunca-en-b2c]]). El usuario que necesita M2M sobre organizaciones en un plan de consumo se encuentra con que **ningún plan B2C lo ofrece**, ni siquiera Professional a $240. La fricción es decidir entre pagar $240 B2C (sin M2M organizacional) o $800 B2B (con M2M organizacional incluido) o buscar la vía Enterprise ("Select Enterprise Plans").

## Nota de verificación

El precio $240 y las características M2M/Add-ons se leen de la sección "Professional" (líneas 53-69) de `sources/2026-11-07-auth0-pricing.md`. El ratio 3,3× Professional B2B/B2C se deriva de la tabla "B2B Base Price by MAUs (monthly)" de la misma fuente.