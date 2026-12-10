---
id: 2026-12-07-workos-faq
type: atom
certainty: solid
sources: [sources/2026-12-07-workos-pricing.md]
links: ["[[2026-1111-workos-connection-counting]]", "[[2026-1206-workos-authkit-active-user-definition]]"]
---
## Claim

WorkOS pricing FAQ as of 2026-12-07:
- **What's a connection?** Each enterprise customer supported with SSO or Directory Sync is one connection, billed the same regardless of IdP or directory service.
- **Does end-user count affect pricing?** No — each connection is billed the same, independent of total number of end users.
- **Can I try WorkOS before paying?** Free to get started; no credit card needed until moving to production.
- **Staging vs Production?** Staging is for testing; all WorkOS products are available in staging at no cost. Production uses real customer data and is billed.
- **Admin Portal without customization?** Yes, Admin Portal is fully functional without customization and is included in all accounts. Custom branding and custom domains available for an additional monthly fee.
- **How are the 1 million free users counted?** User Management is free for up to 1M monthly active users, where a user is active if they perform any action (sign up, sign in, or profile update) within the calendar month.

## Why It Matters

The FAQ clarifies three key pricing dimensions: (1) connection-based billing means cost is independent of customer size or user volume, benefiting teams with large enterprise customers; (2) the 1M MAU free tier is action-based, not passive, which affects when teams exceed the free threshold; (3) staging environment provides full product access without cost, enabling complete SSO/Directory Sync/Audit Logs/Radar validation before going live. Teams can develop and validate their entire identity infrastructure risk-free, only incurring costs when the first enterprise customer moves to production.

## [FRICTION]

> [[2026-1111-workos-connection-counting]] states that connection-based billing is unrelated to user count, which is consistent with this FAQ's explanation. However, [[2026-1111-workos-connection-counting]] was created from the 2026-11-11 capture, while this atom documents the same information from the 2026-12-07 capture. No contradiction exists — the pricing model has been stable across captures. The friction note documents that both atoms cover the same ground, reinforcing that connection billing is a persistent feature of WorkOS pricing and not a recent change.

> [[2026-1206-workos-authkit-active-user-definition]] defines the 1M free MAU threshold with action-based criteria (sign up, sign in, profile update within calendar month). This FAQ atom confirms the same counting method appears in the pricing page footer. Both are consistent: the FAQ provides the public-facing explanation, while this atom documents the technical definition for product pricing purposes.

## Related Atoms

- [[2026-1111-workos-connection-counting]] — connection-based billing is unrelated to user count
- [[2026-1206-workos-authkit-active-user-definition]] — 1M MAU free tier definition
- [[2026-1101-workos-staging-gratis-solo-produccion-se-factura]] — staging vs production environments
- [[2026-12-05-workos-pay-as-you-go]] — Pay as you go tier overview