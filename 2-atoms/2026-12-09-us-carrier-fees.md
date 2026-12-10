---
id: 2026-12-09-us-carrier-fees
type: atom
certainty: solid
sources: [sources/2026-12-09-us.md]
links: ["[[2026-1022-costes-por-categoria-tenant]]", "[[2026-1022-platform-admin-tenants-costes-mrr]]"]
---
## Claim
Additional carrier fees per message vary by destination mobile network operator: AT&T $0.0035 outbound SMS, T-Mobile $0.0045, Verizon $0.0050, US Cellular $0.0062. All other carriers $0.0045. These fees are automatically applied based on the end-user's destination and carrier, and Twilio passes them through without markup.

## Why It Matters
Carrier fees can increase the effective per-message cost by 42-75% above the base $0.0083 rate. For a message traversing Verizon's network, the total cost is $0.0083 + $0.0050 = $0.0133, a 60% increase. For T-Mobile, it's $0.0128 (54% increase). AT&T's $0.0035 fee is the lowest at 42% uplift. These fees apply per message and accumulate rapidly at scale, making them a significant component of total SMS expenditure that must be forecasted in budget models.

## [FRICTION]
> [[2026-12-09-us-sms-phone-numbers]] notes that short codes cost $1000/quarter ($333/month) rental. At 10,000 messages/month on Verizon with $0.005 carrier fee, total carrier fees are $50/month — 15% of the short code rental cost. At 100,000 messages/month, carrier fees ($500/month) exceed the short code rental ($333/month), flipping the cost hierarchy. Users migrating from long codes to short codes must re-evaluate whether throughput justifies the premium, or whether the carrier fees alone make short codes prohibitively expensive at scale.