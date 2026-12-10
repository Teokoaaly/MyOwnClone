---
id: 2026-12-08-auth0-professional-plan
type: atom
certainty: solid
sources: [sources/2026-12-08-auth0-pricing.md]
links: ["[[2026-12-08-auth0-essentials-plan]]", "[[2026-12-08-auth0-enterprise-plan]]", "[[2026-11-30-auth0-professional]]"]
---

## Claim

Auth0's Professional plan costs $240/month and supports up to 500 monthly active users (MAU), providing everything in Essentials plus Use your existing User Database for Logins, Enterprise Multi-Factor Authentication, Custom Token Exchange, Enhanced Attack Protection, and M2M Tokens Add-on. A footnote clarifies: "¹ Upgrade to B2B to continue using EC, Self-Service SSO, and SCIM."

## Why It Matters

Professional targets teams and projects that need added security beyond the Essentials tier. The inclusion of Enterprise MFA, Custom Token Exchange, and Enhanced Attack Protection addresses higher security requirements. Like Essentials, the B2B upgrade footnote applies: users who need Self-Service SSO and SCIM must upgrade to B2B mode, which costs $150/month for Essentials B2B vs $35/month for Essentials B2C, creating a significant price and architecture discontinuity for users who thought they were on a simple $240/month plan.

## [FRICTION]

> [[2026-12-08-auth0-essentials-plan]] (written 2026-12-08) includes the B2B upgrade footnote "¹ Upgrade to B2B to continue using EC, Self-Service SSO, and SCIM." [[2026-12-08-auth0-professional-plan]] (written the same date) contains the identical footnote. Both plans at the same price point ($35 and $240) gate Self-Service SSO and SCIM behind B2B mode, but the footnote appears in both without clarifying that the B2B pricing multiplier (150/800 vs 35/240) is drastically different. A user upgrading Essentials to B2B pays $150/month; a user upgrading Professional to B2B pays $800/month. The same footnote text implies comparable behavior across plans when the economic impact is radically different. Both atoms cannot be completely correct about the equivalence of the B2B upgrade experience — marked for human judgment.