---
id: 2026-11-11-twilio-sms-pricing-rcs
type: atom
certainty: solid
sources: [sources/2026-11-11-twilio-sms-pricing.md]
links: ["[[2026-11-11-twilio-sms-pricing-base-rate]]", "[[2026-11-09-twilio-sms-pricing-carrier-fees]]"]
---

## Claim

Twilio RCS pricing uses the same per-segment base rate as SMS ($0.0083 per 160-character segment for Rich text) but charges Rich Media per message at $0.022 per message (not per segment). RCS Rich Outbound and Inbound are both $0.0083 per message, and RCS Rich Media Outbound and Inbound are $0.022 and $0.0165 respectively. RCS carrier fees vary by carrier: AT&T $0.0045 outbound/inbound for Rich text, T-Mobile $0.0062 outbound/$0.0025 inbound, Verizon $0.005 outbound with no inbound charge, and US Cellular $0.0062 outbound/$0.0025 inbound.

## Why It Matters

RCS introduces a mixed pricing model where Rich text is charged per segment (same as SMS at $0.0083) but Rich Media is charged per message (at $0.022), creating a cost structure that is not directly comparable to SMS without understanding when a message transitions from rich text to media billing. The per-message media charge of $0.022 is identical to MMS flat rate, but RCS Rich text at $0.0083/segment is the same as SMS, meaning a message with both text and media could incur both segment charges and a media charge depending on classification. Carrier fees for RCS are generally higher than SMS for T-Mobile and US Cellular but lower for AT&T and Verizon, making carrier selection a material cost factor for RCS deployments just as with SMS.

[[2026-11-11-twilio-sms-pricing-base-rate]] establishes the per-segment base that RCS Rich text inherits. [[2026-11-09-twilio-sms-pricing-carrier-fees]] documents the carrier fee variation that differs between SMS and RCS schedules, particularly the T-Mobile inbound rate difference ($0.0025 for RCS vs SMS rates).