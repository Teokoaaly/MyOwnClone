---
id: 2026-1130-workos-organization-policies
type: atom
certainty: solid
sources: [sources/2026-11-30-workos-pricing.md]
links: ["[[2026-1130-workos-authkit-pricing]]", "[[2026-1130-workos-sso-pricing]]"]
---
## Claim

**WorkOS Organization auth policies** allow teams to restrict domains, MFA, and SSO per organization. Admins can configure which domains are allowed or blocked, enforce MFA requirements, and specify which SSO providers are permitted within each organization. This enables multi-tenant SaaS platforms to isolate settings per customer or tenant, preventing cross-tenant configuration leakage and supporting compliance requirements.

## Why It Matters

Organization-level auth policies are essential for multi-tenant SaaS platforms serving multiple customers with different security and compliance requirements. The ability to restrict domains per organization prevents tenants from using unauthorized email domains, while per-organization MFA and SSO settings ensure each tenant can enforce their own identity security policies. This isolation reduces administrative overhead and supports SOC 2, ISO 27001, and other compliance frameworks that require tenant-separated configuration.

## [FRICTION]

> No direct friction identified at capture time. The operational implementation of per-organization policies requires careful taxonomy design for domain mapping and MFA enforcement across tenants. Teams with deeply nested organizational hierarchies should validate that policy inheritance does not create unintended security gaps or excessive administrative complexity when scaling to dozens or hundreds of tenants.