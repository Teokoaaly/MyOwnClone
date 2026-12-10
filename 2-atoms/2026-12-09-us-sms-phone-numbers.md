---
id: 2026-12-09-us-sms-phone-numbers
type: atom
certainty: solid
sources: [sources/2026-12-09-us.md]
links: ["[[2026-1022-platform-admin-tenants-costes-mrr]]", "[[2026-1022-costes-por-categoria-tenant]]"]
---
## Claim
Twilio charges different monthly rates for phone number types: Long codes $1.15 (Twilio leased) / $0.50 (BYON), Toll-free $2.15 / $0.50, Random short code $1000 quarterly (plus one-time setup), Vanity short code $1500 quarterly / $500 quarterly (plus $500 one-time MMS fee). All MMS-enabled short codes have a $500 one-time fee at purchase.

## Why It Matters
Phone number rental costs are fixed monthly/quarterly overhead added on top of per-message pricing. Choosing BYON (Bring Your Own Number) can reduce monthly costs by 50-55% compared to Twilio-leased numbers. For high-volume senders, the $1000/quarter short code cost may be justified by throughput needs, while low-volume users should use long codes or toll-free numbers to minimize overhead. The vanity short code premium ($1500 vs $1000) reflects branding value, not technical differences.

## [FRICTION]
> [[2026-12-09-us-sms-base-rate]] establishes $0.0083/segment as the base SMS cost. At typical 1-2 segments per message, the effective per-message cost is $0.0166-$0.0332. Adding the short code rental of $1000/quarter ($333/month) means break-even against long codes occurs only at several thousand messages per month. For most users, long codes or toll-free numbers with lower rental fees produce lower total cost at typical volumes.