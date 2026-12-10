---
id: 2026-1111-workos-connection-counting
type: atom
certainty: solid
sources: [sources/2026-11-11-workos-pricing.md]
links: ["[[2026-1111-workos-pay-as-you-go]]", "[[2026-1111-workos-1m-free-mau]]"]
---

## Claim

A WorkOS connection represents one enterprise customer supported with SSO or Directory Sync, billed the same regardless of the identity provider, directory service, or total number of end users — the number of end users does not affect pricing.

## Why It Matters

Counting by connection rather than end user means cost is predictable and independent of customer size. A startup with 5 end users at one enterprise customer costs the same as a large enterprise with 5,000 end users at one customer, both counted as one connection. This pricing model benefits teams with customers that have many users but limits cost savings for those with many small customers.

## [FRICTION]

> [[2026-1111-workos-pay-as-you-go]] mentions "first 1 million active users free" under the User Management pricing, while this atom claims per-connection billing is unrelated to user count. Both are consistent: the 1M free MAU applies to User Management specifically, while SSO and Directory Sync bill per connection regardless of MAU. The friction: a team with one enterprise customer having 1M+ monthly active users could owe for User Management once they exceed the free tier, while SSO/Directory Sync costs remain unchanged — two different pricing dimensions that can overlap but are not the same.