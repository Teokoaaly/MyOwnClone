---
id: 2026-12-08-twilio-sms-pricing-features-and-fees
type: atom
certainty: tentative
sources: [sources/2026-12-08-twilio-sms-pricing.md]
links: ["[[2026-12-03-twilio-sms-pricing]]"]
---

## Claim

Twilio offers optional SMS features and per-message fees that add to the base message cost: the Engagement Suite (link shortening, click tracking, message scheduling) costs $0.015 per outbound SMS, with the first 1,000 messages free monthly; the Compliance Toolkit (using AI to proactively address possible non-compliant SMS) costs $0.015 per outbound SMS; and messages terminating in a "Failed" status incur a processing fee of $0.001 per message. US mobile carriers also apply additional per-message carrier fees automatically based on the destination network (e.g., AT&T $0.0035, T-Mobile $0.0045, Verizon $0.005, US Cellular $0.005 for long codes), which Twilio passes through without margin. A2P 10DLC and RCS senders are subject to carrier registration onboarding fees, though the captured source does not specify exact amounts.

## Why It Matters

The Engagement Suite and Compliance Toolkit each add $0.015 per outbound SMS, meaning a message with both features enabled costs an additional $0.030 on top of the base rate and carrier fees. For a campaign of 100,000 messages, this compounds to $3,000 in feature fees alone—more than double the base message cost at $0.0083/segment. When combined with carrier fees (range $0.0025–$0.005 per message) and the $0.001 per-failure processing fee, the total cost per message can easily reach $0.02–$0.03 or higher for high-failure-rate campaigns. The failed-message fee of $0.001 only applies to messages that terminate in "Failed" status, but even a 1% failure rate on 100,000 messages adds $100 in processing fees. For enterprises using A2P 10DLC or RCS, the carrier registration onboarding fees (reported elsewhere as $500–$1,500 for 10DLC, $290 for RCS sender onboarding) represent upfront costs separate from per-message pricing, but they are necessary for compliant delivery and should be factored into total cost of ownership models. The carrier fees are passed through without margin by Twilio, meaning the per-message costs listed are the exact amounts carriers charge, and businesses budgeting SMS campaigns must account for this layered cost structure: base rate + carrier fee + optional features + failure fee = true per-message cost.

[[2026-12-08-twilio-sms-pricing-sms-mms-table]]
[[2026-12-08-twilio-sms-pricing-carrier-fees]]
[[2026-12-08-twilio-sms-pricing-rcs]]
## [FRICTION]

> [[2026-12-07-twilio-sms-pricing-committed-discounts]] (capturada el 2026-12-07) already established that Twilio's headline claim of "Transparent, scalable, usage-based pricing" and "Only pay for what you use. Don't get stalled by contracts" directly contradicts the "Committed-use discounts" section and the layered cost structure (base rate + carrier fees + optional features + failure fees). This 2026-12-08 capture repeats the same source material, confirming the contradiction is stable across captures. Both atoms cannot be completely correct in their implications: the headline claims contract-free pricing, while the actual pricing includes carrier fees, optional feature add-ons ($0.015/SMS), failure processing fees ($0.001/message), and A2P 10DLC/RCS onboarding fees that significantly increase the true per-message cost. Marcado para juicio humano, no auto-resuelto: the contradiction is confirmed stable, not a transient capture artifact.