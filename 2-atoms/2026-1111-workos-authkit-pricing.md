---
id: 2026-1111-workos-authkit-pricing
type: atom
certainty: solid
sources: [sources/2026-11-11-workos-pricing.md]
links: ["[[2026-1111-workos-1m-free-mau]]", "[[2026-1111-workos-sso-pricing]]"]
---

## Claim

AuthKit pricing is $0 per month for up to 1 million monthly active users, then $2,500 / mo per additional 1M users, with volume pricing tiers that scale down per-user as MAU increases.

## Why It Matters

AuthKit's free tier up to 1M MAU makes enterprise-grade authentication accessible to early-stage products. The volume pricing model means cost per user decreases at scale, aligning costs with actual product success — a key consideration for founders deciding between building auth in-house vs. using a third-party service.

## [FRICTION]

> [[2026-1111-workos-1m-free-mau]] defines the 1M MAU free tier for User Management generally, while this atom applies the same threshold specifically to AuthKit's feature set (social auth, MFA, RBAC). Both reference the 1M breakpoint, but AuthKit includes additional capabilities beyond basic user management. The friction: a team could stay under 1M MAU and use AuthKit free, but would lose access to advanced features like social auth and MFA if those are required for their use case, even though the MAU count is within the free tier.