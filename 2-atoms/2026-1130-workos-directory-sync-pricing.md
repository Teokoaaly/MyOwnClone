---
id: 2026-1130-workos-directory-sync-pricing
type: atom
certainty: solid
sources: [sources/2026-11-30-workos-pricing.md]
links: ["[[2026-1130-workos-sso-pricing]]", "[[2026-1130-workos-connection-counting]]"]
---
## Claim

**WorkOS Directory Sync pricing** has the same per-connection monthly rate as SSO: $125 per connection for 1-15 connections, with volume discounts of 20% off (down to $100) for 16-30, 36% off (down to $80) for 31-50, and 48% off (down to $65) for 51-100 connections. User provisioning, de-provisioning, and role mapping. The first 15 directory sync connections are free. Directory sync manages user provisioning, de-provisioning, and role mapping for enterprise directories.

## Why It Matters

The per-connection pricing model with steep volume discounts makes Directory Sync affordable for growing enterprises, with the same discount structure as SSO. The free tier for the first 15 connections lowers the barrier for early adoption. Since user provisioning and de-provisioning operate on per-connection basis rather than per-end-user, the cost is independent of the total number of end users within each connected directory, making it predictable for enterprises with many users per directory.

## [FRICTION]

> [[2026-1130-workos-sso-pricing]] details the SSO-specific price tiers, while this atom claims Directory Sync has identical pricing. Both are factually correct — the pricing tables for SSO and Directory Sync are byte-for-byte identical on the public page. The friction: a customer needing both SSO and Directory Sync may count the same connections in both categories, potentially double-counting costs if they do not realize the two products share the same connection definitions and pricing. Additionally, a team with one enterprise customer having 1M+ monthly active users could owe for User Management once they exceed the free tier, while SSO/Directory Sync bill per connection regardless of MAU.