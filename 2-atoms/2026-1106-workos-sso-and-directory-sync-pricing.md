---
id: 2026-1106-workos-sso-and-directory-sync-pricing
type: atom
certainty: solid
sources: [sources/2026-11-06-workos-pricing.md]
links: ["[[2026-1105-workos-la-etiqueta-available-for-all-accounts-sigue-descolocada-en-la-sexta-captura]]", "[[2026-1031-workos-authkit-primer-millon-de-mau-gratis]]"]
---
## Claim
**SSO and Directory Sync** are priced per connection (enterprise customer/group of end users), not per end user. Pricing has four volume discount tiers:
- 1-15 connections: $125 / ea / mo
- 16-30 connections: 20% off, $100 / ea / mo
- 31-50 connections: 36% off, $80 / ea / mo
- 51-100 connections: 48% off, $65 / ea / mo
- 100+ connections: "Need additional scale? Talk to us"

Both SSO and Directory Sync share this identical pricing structure. A "connection" represents one enterprise customer supported with SSO or Directory Sync, regardless of the number of end users, IdP, or directory service.

## Why It Matters
For products serving multiple enterprise customers (like MyOwnClone), the cost scales with the number of customer accounts, not total users. At 5 connections, the cost is $500/mo; at 50 connections, $4,000/mo; and at 100+ connections, custom pricing applies. This connection-based model is favorable compared to per-user pricing for B2B SaaS where each enterprise customer may have hundreds or thousands of users, making the per-connection cost negligible relative to the revenue per enterprise customer. However, for products with many small enterprise customers, the $125/minimum per connection can be costly compared to seat-based pricing.

## [FRICTION]
> The page states "vs $100 to build it yourself" for both SSO and Directory Sync, but does not define what "building it yourself" encompasses (infrastructure, maintenance, IdP integration effort). For a team with existing SAML/OIDC expertise and minimal IdP count, the $125/connection/mo may be significantly higher than the true internal cost of a custom implementation, while for teams without SAML experience the comparison is less meaningful. Additionally, the 100+ connection threshold has no published price — "Talk to us" creates a sales-qualified gap that may deter large-scale pilots.

---