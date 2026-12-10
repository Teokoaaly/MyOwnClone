---
id: 2026-12-05-workos-sso-pricing
type: atom
certainty: solid
sources: [sources/2026-12-05-workos-pricing.md]
links: ["[[2026-12-05-workos-pricing]]", "[[2026-1102-workos-el-plan-scale-perdio-revision-trimestral-y-configuracion]]", "[[2026-1111-workos-connection-counting]]"]
---
## Claim
WorkOS SSO pricing is **per-connection tiered**: 1-15 connections $125 each, 16-30 connections 20% off at $100 each, 31-50 connections 36% off at $80 each, 51-100 connections 48% off at $65 each.

## Why It Matters
SSO and Directory Sync share identical tiered pricing structures, billed per connection regardless of MAU. For MyOwnClone, this means enterprise customer onboarding costs scale with the number of IdP connections, not user volume. A team with one enterprise customer having 1M+ monthly active users could owe for User Management once they exceed the free tier, while SSO/Directory billing is independent of MAU and depends solely on connection count.