---
id: 2026-12-04-workos-pricing-directory-sync
type: atom
certainty: solid
sources: [sources/2026-12-04-workos-pricing.md]
links: ["[[2026-12-04-workos-pricing]]", "[[2026-1031-workos-conexion-por-cliente-corporativo-no-por-usuarios]]"]
---
## Claim
WorkOS Directory Sync pricing mirrors the SSO tiered structure: **1-15 connections: $125 / ea**, **16-30 connections: $100 / ea (20% off)**, **31-50 connections: $80 / ea (36% off)**, **51-100 connections: $65 / ea (48% off)**, **100+: contact sync**. Directory provisioning, de-provisioning, and role mapping follow the same volume discount model as Single Sign-On.

## Why It Matters
Directory Sync cost follows the same staircase as SSO, meaning enterprises adding many directory connections (e.g., Azure AD, Okta, Google Workspace) benefit from the same volume discounts. For MyOwnClone, this implies that the cost of user provisioning across N directories scales the same way as SSO — the more connections a tenant adds, the lower the per-connection marginal cost, supporting enterprise-friendly TCO calculations.

## [FRICTION]
> The Oct 2026 atom [[2026-1031-workos-conexion-por-cliente-corporativo-no-por-usuarios]] argues that WorkOS costs are per-connection (not per-user), inverting the Auth0 model that charges by MAU. This atom confirms that reading: both Directory Sync and SSO use per-connection tiered pricing, reinforcing that WorkOS's cost model is connection-count, not user-count, driven. No friction — the Dec 2026 capture explicitly lists Directory Sync with the exact same tiered rates as SSO, validating the per-connection interpretation.