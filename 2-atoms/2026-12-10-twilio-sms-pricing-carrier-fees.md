---
id: 2026-12-10-twilio-sms-pricing-carrier-fees
type: atom
certainty: solid
sources: [sources/2026-12-10-twilio-sms-pricing.md]
links: [["2026-12-10-twilio-sms-pricing"]]
---
## Claim

**Twilio carrier fees per message**: Additional per-message fees that vary by carrier network and message type (SMS vs MMS, long code vs toll-free vs short code). Carrier fees are automatically applied and passed through by Twilio without margin.

## Why It Matters

Carrier fees represent a significant layer on top of Twilio's base $0.0083/segment rate. On long codes, AT&T's $0.0035 fee increases the per-segment cost by 42% to $0.0118, while Verizon's $0.005 fee pushes it to $0.0133 (60% increase). T-Mobile's lower inbound fee of $0.0025 reduces costs for inbound messaging relative to outbound. For MMS, carrier fees can double the per-message cost from $0.022 to $0.031–$0.032 on long codes. These fees are automatically applied by carriers and passed through by Twilio without margin, meaning the listed amounts are the exact carrier charges. Businesses must account for these variable carrier fees when budgeting SMS/MMS campaigns, as the effective cost per message can vary significantly depending on the recipient's carrier network.

## Frictions

> Carrier fees represent a significant layer on top of Twilio's base $0.0083/segment rate. On long codes, AT&T's $0.0035 fee increases the per-segment cost by 42% to $0.0118, while Verizon's $0.005 fee pushes it to $0.0133.

> For MMS, carrier fees can double the per-message cost from $0.022 to $0.031–$0.032 on long codes, yet these fees are not always prominently disclosed on the pricing page.

> T-Mobile's lower inbound fee of $0.0025 versus outbound $0.0045 creates an asymmetry that favors inbound messaging economics but may not be obvious when planning mixed-direction campaigns.

[[FRICTION>
> Carrier fees can increase effective costs by 42-100% depending on carrier and message type.
</friction>