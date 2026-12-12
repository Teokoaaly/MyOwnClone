---
id: 2026-12-10-twilio-sms-pricing-base-rate
type: atom
certainty: solid
sources: [sources/2026-12-10-twilio-sms-pricing.md]
links: [["2026-12-10-twilio-sms-pricing"]]
---
## Claim

**Twilio SMS base rate**: $0.0083 per 160-character segment for outbound SMS in the United States. This rate applies across long codes, toll-free numbers, and short codes. MMS base rate is $0.022 per message.

## Why It Matters

The $0.0083 per-segment rate is the published "pay-as-you-go" price for standard SMS messaging. However, this base rate does not include carrier passthrough fees, which vary by network operator and can increase the effective cost by 42-60% on long codes. For budgeting purposes, organizations should account for the possibility that the true cost per message will exceed the published base rate once carrier fees are applied. The MMS base rate of $0.022 per message includes media delivery up to 5 MB and up to 1,600 characters of text, but again excludes carrier fees.

## Frictions

> The $0.0083 base rate does not include carrier fees, which can increase effective costs by 42-60% on long codes. Users budgeting only the base rate will underestimate actual messaging costs.

[[FRICTION>
> Base $0.0083/segment rate excludes carrier fees that vary by operator.
</friction>