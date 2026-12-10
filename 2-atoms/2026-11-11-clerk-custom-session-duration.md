---
id: 2026-11-11-clerk-custom-session-duration
type: atom
certainty: solid
sources: [raw/articles/2026-11-11-clerk-pricing.md]
links: []
---
## Claim
Custom session duration: Hobby is fixed at 7-day session lifetime, while Pro and Business include custom session duration from 5 minutes to 10 years — this feature alone is a key differentiator for applications requiring short-lived sessions (marketplaces, ephemeral services) or long-lived sessions (enterprise SSO, remember-me flows).

## Why It Matters
The ability to set custom session duration from 5 minutes to 10 years enables use cases ranging from frictionless sign-in flows to regulated enterprise compliance, and the Hobby plan's fixed 7-day session may be too long for apps wanting shorter session lifetimes without upgrading to Pro.

## [FRICTION]
> Hobby plan has \"Fixed, 7 day session lifetime\" while Pro offers \"Custom session duration\" from 5 minutes to 10 years, but the pricing page does not specify whether Hobby's 7-day session is hard-coded or if there is an undocumented mechanism to adjust it, and Pro's \"Custom session duration\" range lacks examples of typical use-case mappings (e.g., what \"5 minutes\" vs \"24 hours\" vs \"10 years\" means for session token rotation).