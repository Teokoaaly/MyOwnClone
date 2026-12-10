---
id: 2026-12-09-us-sms-base-rate
type: atom
certainty: solid
sources: [sources/2026-12-09-us.md]
links: ["[[2026-1022-costes-por-categoria-tenant]]", "[[myownclone]]"]
---
## Claim
The base rate to send or receive standard outbound or inbound SMS segments in the US is $0.0083 per 160-character segment across long codes, toll-free numbers, and short codes. This is the foundational pricing unit for all SMS cost calculations.

## Why It Matters
All Twilio SMS pricing begins from this $0.0083 per-segment rate. Volume discounts, carrier fees, and optional add-ons are calculated on top of this base. Understanding this unit is essential for computing total cost of ownership, comparing against competitors, and determining break-even points for messaging volume. Without this baseline, any cost projection for SMS communication is unfounded.

## [FRICTION]
> [[2026-12-09-us-mms-pricing]] notes MMS is billed at a flat rate of $0.022 per message, which appears 2.65x the per-segment SMS rate. However, MMS carries up to 1,600 characters or 5 MB media, whereas SMS is limited to 160 characters per segment. The true cost comparison depends on whether the message fits in a single SMS segment or requires multi-segment billing, and whether media attachment is required.