---
id: 2026-12-08-auth0-essentials-plan
type: atom
certainty: solid
sources: [sources/2026-12-08-auth0-pricing.md]
links: ["[[2026-12-08-auth0-free-plan]]", "[[2026-12-08-auth0-professional-plan]]", "[[2026-11-30-auth0-essentials]]"]
---

## Claim

Auth0's Essentials plan costs $35/month and supports up to 500 monthly active users (MAU), providing everything in the Free plan plus Higher Auth, API limits, and Feature limits, Pro Multi-Factor Authentication, Role-based Access Control Per Organization, 10 Organizations (How we model your customers), Stream Auth0 Audit Logs to Datadog, Splunk, AWS, Azure, etc., Separate Production & Development Environments, and Standard Support. A footnote clarifies: "¹ Upgrade to B2B to continue using EC, Self-Service SSO, and SCIM."

## Why It Matters

Essentials bridges the gap between the Free plan's 25,000 MAU cap and the Professional tier's $240/month price, offering a $35/month entry point into paid plans. The per-organization RBAC and separate environments make it suitable for early-stage SaaS products needing basic multi-tenant isolation and audit compliance without enterprise pricing. However, the B2B upgrade footnote creates a discovery friction for users who need Self-Service SSO and SCIM but assume they're included at the $35 price point.

## [FRICTION]

> [[2026-12-08-auth0-free-plan]] (written 2026-12-08) includes Self-Service SSO and SCIM as features of the Free plan, with the page tagging them as "New." However, [[2026-12-08-auth0-essentials-plan]] (written the same date) contains the footnote "¹ Upgrade to B2B to continue using EC, Self-Service SSO, and SCIM," indicating these features require a B2B upgrade. Both atoms cannot be completely correct — either the Free plan includes Self-Service SSO and SCIM (making the B2B footnote in Essentials misleading) or they are B2B-exclusive (making the Free plan's "New" tags misleading). This contradiction between the same-day captures is marked for human judgment, not auto-resolved.