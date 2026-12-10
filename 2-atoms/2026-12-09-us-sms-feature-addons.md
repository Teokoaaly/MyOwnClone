---
id: 2026-12-09-us-sms-feature-addons
type: atom
certainty: solid
sources: [sources/2026-12-09-us.md]
links: ["[[2026-1022-costes-por-categoria-tenant]]", "[[myownclone]]"]
---
## Claim
Optional SMS feature add-ons include Engagement Suite ($0.015 per outbound SMS, first 1,000 free monthly) for link shortening/click tracking and message scheduling, and Compliance Toolkit ($0.015 per outbound SMS) which uses AI to proactively address possible non-compliant SMS. Both are billed per outbound SMS segment.

## Why It Matters
For high-volume senders, these add-ons can double or triple the effective per-message cost. Engagement Suite at $0.015/segment adds 180% to the base $0.0083 rate. Compliance Toolkit adds another 180%. If both are enabled, the effective cost per segment becomes $0.0433 versus $0.0083 base — a 5.2x increase. Organizations must evaluate whether link tracking, click data, or AI compliance assistance is worth the cost premium for their use case. The first 1,000 Engagement Suite messages free monthly mitigates the cost for low-volume senders.

## [FRICTION]
> [[2026-12-09-us-sms-base-rate]] establishes $0.0083/segment as the base. Adding both Engagement Suite and Compliance Toolkit at $0.015 each yields $0.0433/segment total. For a campaign of 500,000 messages, the base cost is $4,150, add-ons add $7,500, making the total $11,650 — an add-on burden of 182% over base. The friction is that add-ons are opt-in but billed per outbound message; senders who don't explicitly disable them assume they're not enabled, yet the pricing page presents them as available features that activate upon use. Organizations must audit which add-ons are active in their Twilio console to avoid unexpected cost spikes.