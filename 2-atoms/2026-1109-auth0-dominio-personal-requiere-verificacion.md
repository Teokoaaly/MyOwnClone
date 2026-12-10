---
id: 2026-1109-auth0-dominio-personal-requiere-verificacion
type: atom
certainty: solid
sources: [sources/2026-11-09-auth0-com-pricing.md]
links: ["[[2026-1101-auth0-numero-de-tenants-por-plan]]", "[[2026-1101-auth0-definicion-de-mau-y-cobro-al-escalon-superior]]"]
---
## Claim
Auth0's pricing page requires credit card verification for custom domains, as noted by the footnote "*credit card verification required for custom domains" appearing on the Free, Essentials, Professional, and Enterprise plan cards. This means users cannot configure a custom domain without providing a credit card, even on paid plans where the base subscription is already paid.

## Why It Matters
The credit card requirement for custom domains creates an onboarding friction point for users who want to use a branded login domain without entering payment information. This is particularly notable on the Free plan, where no credit card is needed for authentication itself but is required for custom domain setup. For organizations with compliance or procurement processes that restrict credit card use, this requirement can block adoption until administrative approval is obtained. The footnote's presence across all plan tiers suggests this is a platform-level policy rather than a per-plan feature gate.

## [FRICTION]
> No contradictions with existing atoms. The credit card requirement for custom domains is a platform policy documented on the pricing page itself. Existing atoms about plan features and pricing (e.g., [[2026-1101-auth0-numero-de-tenants-por-plan]], [[2026-1101-auth0-definicion-de-mau-y-cobro-al-escalon-superior]]) do not address this specific gate, so no friction is raised — this atom merely documents the requirement as observed.

---