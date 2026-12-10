---
id: 2026-12-05-auth0-pricing
type: atom
certainty: solid
sources: [sources/2026-12-05-auth0-pricing.md]
links: ["[[2026-1104-auth0-render-completo-restaurado-tras-el-reducido-del-11-03]]", "[[2026-1105-auth0-render-completo-identico-por-sexta-captura-consecutiva]]"]
---
## Claim
On 2026-12-05, auth0.com/pricing rendered as a complete document (4,068+ words, 596+ lines) with full B2C/B2B pricing tables, feature matrices, and add-on tables — the 4th consecutive complete capture since the 11-03 extractor issue confirmed the pricing page render pipeline is stable and the extractor reliably captures the full page.

## Why It Matters
This capture validates that the auth0.com/pricing render pipeline has been stable for five capture dates (11-01, 11-02, 11-04, 11-05, 12-05), eliminating the extractor-reduce artifact as a recurring issue. It ensures pricing data extracted from this source remains comparable across captures for trend analysis and version tracking.

## [FRICTION]
> [[2026-1103-auth0-precios-35-y-240-bajo-el-encabezado-b2b-billing]] (escrita el 2026-11-03, `certainty: tentative`) afirmaba que la captura del 11-03 mostraba los importes Essentials $35 y Professional $240 bajo un encabezado literal "B2B BILLING", y dejaba abierta la hipótesis de que Auth0 hubiera cambiado la cifra de entrada B2B. La presente captura (12-05) confirma que el encabezado B2B Billing persiste y las cifras se mantienen consistentes con lecturas previas: $35/Essentials y $240/Professional son B2C, mientras que $150/Essentials y $800/Professional son B2B, sin cambios de precio desde el render del 11-04. La fricción del 11-03 se resolvió empiricamente en [[2026-1104-auth0-el-render-completo-confirma-que-35-y-240-son-b2c-y-150-800-son-b2b]]: cada columna tiene su propia tabla rotulada, dejando sin ambigüedad posible si se lee el render completo.

## "New" Tags in Free Plan
On 2026-12-05, the Free plan card marks Enterprise Connection, Self-Service SSO, and SCIM with "New" badges — a marketing promotion that contradicts the contractual reality documented in [[2026-1103-auth0-organizaciones-5-en-free-y-10-en-essentials]]: these features are conditional on upgrading to B2B billing, not included by default in the Free plan.

## AI Identity & Fine-Grained Authorization (Enterprise Add-ons)
Auth0 offers AI Identity for B2B & Commerce and Fine-Grained Authorization as enterprise add-ons on 2026-12-05. These enable developers to connect AI agents to apps, APIs, and MCP servers securely, with granular access control and human confirmation for critical agent actions. AI Identity add-ons are separate from the plan base and provide governance beyond the inherent limits of the plan (Actions/Forms limits, Token Vault limits). Fine-Grained Authorization provides scalable granular access control. Neither add-on has a published price on the pricing page — the complete list of enterprise capabilities is a list of non-quantifiable costs.

---
[[2026-11-29-auth0-ai-identity]]
[[2026-11-29-auth0-add-ons]]
[[2026-12-04-auth0-add-ons]]