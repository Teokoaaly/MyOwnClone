---
id: 2026-1130-workos-sso-pricing
type: atom
certainty: solid
sources: [sources/2026-11-30-workos-pricing.md]
links: ["[[2026-1130-workos-connection-counting]]", "[[2026-1130-workos-directory-sync-pricing]]"]
---
## Claim

**WorkOS SSO pricing** is $125 per connection per month for 1-15 connections, with volume discounts: 20% off (down to $100) for 16-30 connections, 36% off (down to $80) for 31-50 connections, and 48% off (down to $65) for 51-100 connections. Enterprise SSO with SAML and OIDC support. The first 15 enterprise connections are free.

## Why It Matters

The per-connection pricing model with steep volume discounts makes SSO affordable for growing enterprises. A company with 100 connections paying $65 each ($6,500/mo) spends significantly less than at the $125 entry point, and the discount structure incentivizes consolidating multiple identity providers or directories under WorkOS. The free tier for the first 15 connections lowers the barrier for early adoption.

## [FRICTION]

> [[2026-1130-workos-directory-sync-pricing]] claims Directory Sync has identical pricing structure to SSO, while this atom details the SSO-specific price tiers. Both are factually correct — the pricing tables for SSO and Directory Sync are byte-for-byte identical on the public page. The friction: a customer needing both SSO and Directory Sync may count the same connections in both categories, potentially double-counting costs if they do not realize the two products share the same connection definitions and pricing.