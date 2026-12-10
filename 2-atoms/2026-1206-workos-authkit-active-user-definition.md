--- 
id: 2026-1206-workos-authkit-active-user-definition 
type: atom 
certainty: solid 
sources: [sources/2026-12-06-workos-com-19ad58a5a2.md] 
links: ["[[2026-1111-workos-1m-free-mau]]", "[[2026-1107-workos-authkit]]"] 
--- 

## Claim

WorkOS User Management is free for up to 1 million monthly active users, where a user is considered active if they perform any user action within the calendar month (for example: sign up, sign in, or profile update). The 2026-12-06 capture explicitly defines "active user" by action-based criteria rather than passive tracking, and Contact us is recommended for volume pricing questions beyond the 1M threshold.

## Why It Matters

The 1M free MAU threshold removes the primary cost barrier for early-stage startups and side projects. Teams can build and grow their user base without paying for authentication infrastructure until they exceed 1 million monthly active users. The action-based definition provides clarity: a user who signs up and never returns still counts as active for the month if they performed any action, which helps teams model their expected MAU more predictably.

## [FRICTION]

> [[2026-1107-workos-authkit]] states AuthKit pricing starts at $0 for up to 1M MAU and $2.50 / mo per additional 1M users, while this atom defines the free tier boundary at exactly 1M MAU with an action-based activation criteria. Both are consistent: the 1M threshold applies to User Management broadly, and AuthKit pricing extends this model to include social auth, MFA, and RBAC features at the same volume breakpoint. The friction: a team exceeding 1M MAU but with modest engagement (e.g., users who sign up once per month) may hit the $2,500 / mo AuthKit pricing tier sooner than expected if they assumed the free tier applied differently to their usage pattern. The action-based definition means even minimal interactions trigger the "active" count, potentially accelerating the transition from free to paid pricing blocks.
