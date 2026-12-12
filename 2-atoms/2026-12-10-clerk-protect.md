---
id: 2026-12-10-clerk-protect
type: atom
certainty: solid
sources: [sources/2026-12-10-clerk-pricing.md]
links: ["[[2026-12-10-clerk-b2b-auth]]"]
---
## Claim
Clerk Protect provides fraud and abuse protection built into every sign-up and sign-in, including brute force prevention on by default at no cost, and basic protections with Captcha challenges, device checks, and more. The Business plan includes advanced protections with rate limits, network-type blocks, and country restrictions.

## Why It Matters
Built-in fraud protection reduces the security overhead for applications of all sizes. The tiered protection model (basic free, advanced on Business) means growing applications must upgrade to Business to get rate limiting and geographic restrictions, which are critical for applications exposed to brute force attacks or regional compliance requirements.

## [FRICTION]
> MRU tracking for Protect checks may overlap with B2B Authentication MRO counts, creating accounting friction in cost allocation. Per [clerk B2B auth](/atoms/2026-12-10-clerk-b2b-auth), 100 MRO are included free per app, while Protect charges $0.002 per check above 10k free per month — the interaction between these two free tiers requires careful MRU categorization to avoid double-charging or under-reporting.