---
id: 2026-1130-workos-authkit-pricing
type: atom
certainty: solid
sources: [sources/2026-11-30-workos-pricing.md]
links: ["[[2026-1130-workos-1m-free-mau]]", "[[2026-1130-workos-sso-pricing]]"]
---
## Claim

**AuthKit pricing** starts at $0 for up to 1 million monthly active users (MAU), where a user is considered active if they perform any user action (sign up, sign in, or profile update) within the calendar month. Beyond 1M MAU, pricing is $2.50 / mo per additional 1M users. AuthKit includes user management with social auth (Microsoft, Google, and more), email + password with automatic password strength and leak detection, magic auth (passwordless six-digit codes via email), multi-factor auth (TOTP and SMS), email verification, organization auth policies, JIT user provisioning, role-based access control (RBAC), and biometric/passkey auth.

## Why It Matters

The 1M MAU free tier removes the primary cost barrier for early-stage startups and side projects using AuthKit. Teams can build and grow their user base without paying for authentication infrastructure until they exceed 1 million monthly active users. The volume breakpoint at 1M MAU also serves as the pricing boundary for complementary WorkOS products like Radar and Audit Logs, creating a consistent cost model across the platform.

## [FRICTION]

> [[2026-1130-workos-1m-free-mau]] defines the 1M MAU free tier for User Management generally, while this atom applies the same threshold specifically to AuthKit's feature set (social auth, MFA, RBAC). Both reference the 1M breakpoint, but AuthKit includes additional capabilities beyond basic user management. The friction: a team could stay under 1M MAU and use AuthKit free, but would lose access to advanced features like social auth and MFA if those are required for their use case, even though they haven't exceeded the MAU threshold.