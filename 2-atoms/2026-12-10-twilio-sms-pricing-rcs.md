---
id: 2026-12-10-twilio-sms-pricing-rcs
type: atom
certainty: solid
sources: [sources/2026-12-10-twilio-sms-pricing.md]
links: [["2026-12-10-twilio-sms-pricing"]]
---
## Claim

**Twilio RCS pricing**: RCS Rich Outbound and RCS Rich Inbound cost $0.0083 per segment (same base rate as SMS). RCS Rich Media Outbound costs $0.022 per message, and RCS Rich Media Inbound costs $0.0165 per message. RCS senders launching on US carriers are subject to carrier onboarding fees. Carrier fees for RCS vary by operator (AT&T $0.0045 outbound, T-Mobile $0.0025 inbound, Verizon $0.005 outbound, US Cellular $0.0025 inbound, All other carriers $0.0045 outbound/$0.0045 inbound).

## Why It Matters

RCS pricing mirrors the SMS structure with the same base $0.0083/segment rate for rich text messages, but adds media-specific pricing ($0.022 per message for Rich Media) and carrier onboarding fees for new RCS senders. The key advantage of RCS over SMS is the ability to send branded, interactive messages with rich content, but the cost structure is similar at the base level. However, carrier onboarding fees and variable carrier passthrough fees can make RCS more expensive in practice, especially for senders launching on multiple carrier networks.

## Frictions

> RCS same base price as SMS ($0.0083/segment) but carrier onboarding fees for new senders add unquantified upfront costs not reflected in the per-message pricing displayed on the pricing page.

> RCS Rich Media at $0.022 per message is charged per message (not per segment), which can make it more or less expensive than SMS depending on message length and segmentation patterns.

[[FRICTION>
> RCS carrier onboarding fees for new senders are not transparent on the pricing page and may represent a significant barrier to entry.
</friction>