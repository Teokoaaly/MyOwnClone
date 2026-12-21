---
id: 2026-12-13-workos-sso-pricing
type: atom
certainty: solid
sources: [sources/2026-12-13-workos-pricing.md]
links: ["[[2026-12-13-workos-directory-sync-pricing]]", "[[2026-12-13-workos-pay-as-you-go]]"]
---

## Claim

WorkOS SSO pricing is **per-connection tiered**: 1-15 connections $125 each, 16-30 connections 20% off at $100 each, 31-50 connections 36% off at $80 each, 51-100 connections 48% off at $65 each.

## Why It Matters

SSO and Directory Sync share identical tiered pricing structures, billed per connection regardless of MAU. For MyOwnClone, this means enterprise customer onboarding costs scale with the number of IdP connections, not user volume. A team with one enterprise customer having 1M+ monthly active users could owe for User Management once they exceed the free tier, while SSO/Directory billing is independent of MAU and depends solely on connection count.

## [FRICTION]

> No friction identified for this capture. SSO pricing is consistent across 2026-12-05 and 2026-12-13 captures, confirming the four-tier structure ($125 → $100 → $80 → $65) remains stable.