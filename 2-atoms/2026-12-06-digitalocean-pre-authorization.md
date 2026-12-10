---
id: 2026-12-06-digitalocean-pre-authorization
type: atom
certainty: solid
sources: [sources/2026-12-06-www-digitalocean-com-6ce58a2ca0.md]
links: ["[[2026-11-11-digitalocean-free-trial]]", "[[2026-11-30-digitalocean-refund-policy]]"]
---

## Claim

When you add a card, DigitalOcean may send a temporary pre-authorization request to the issuing bank. This pre-authorization charge is immediately released by DigitalOcean but may take a few days to clear from your card depending on the bank. These temporary pre-authorizations are typically $1 but can vary in range and are immediately canceled by DigitalOcean.

## Why It Matters

The pre-authorization step serves as a card validation mechanism when adding a new payment method to an account. It confirms the card is active and capable of receiving charges without actually initiating a billing cycle charge. For users, the key practical effect is a temporary hold on funds that resolves quickly on DigitalOcean's end but may linger on the bank's side. This differs from actual Droplet billing, which occurs at the end of the monthly cycle or upon exceeding a usage threshold, and from promotional credit expiration, which has a fixed period (e.g., 90 days). Understanding this distinction helps users distinguish between legitimate temporary holds and actual charges when reviewing their bank statements.

## Friction

> [[2026-11-11-digitalocean-free-trial]] discusses promotional credits for new users with expiration periods (e.g., 90 days for a $5 credit), which is a different mechanism from pre-authorization. Pre-authorization is a card validation step that occurs when adding any payment method, not limited to new users or trial periods. The free-trial atom's focus on credit expiration does not address the pre-authorization workflow, and the two can coexist without conflict: one governs credit availability, the other governs payment method validation.