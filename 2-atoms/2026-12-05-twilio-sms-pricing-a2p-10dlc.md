---
id: 2026-12-05-twilio-sms-pricing-a2p-10dlc
type: atom
certainty: tentative
sources: [sources/2026-12-05-twilio-sms-pricing.md]
links: ["[[2026-1101-twilio-a2p-10dlc-no-publica-diferencial-de-tarifa-frente-a-p2p]]", "[[2026-12-04-twilio-sms-pricing-features-and-fees]]"]
---
## Claim

US mobile carriers apply additional per-message carrier fees automatically based on the destination network (for example, AT&T charges $0.0035 for outbound SMS, while T-Mobile charges $0.0045). Additionally, US A2P 10DLC and RCS senders are subject to carrier registration onboarding fees. Twilio passes the fees through so users know exactly what they're paying, without increasing the price charged by the carriers. A failed message processing fee of $0.001 per message will be applied only to messages that terminate in a "Failed" status.

## Why It Matters

Carrier passthrough fees mean that the effective cost per SMS message varies by destination carrier, with rates ranging from $0.0025 (Other Group A short codes) to $0.005 (Verizon long codes). For A2P 10DLC senders, the carrier registration onboarding fee is a necessary upfront cost (reported elsewhere as $500–$1,500) that enables compliant messaging through The Campaign Registry. Without proper 10DLC registration, messages risk being filtered or blocked by carriers. The $0.001 per-failure processing fee only applies to messages terminating in "Failed" status, but even modest failure rates can add significant costs at scale. RCS senders also face carrier onboarding fees ($290 reported elsewhere) as a separate upfront cost. Businesses must budget for both the variable per-message carrier fees and the fixed onboarding costs when planning A2P or RCS campaigns, as these can represent 20-30% or more of total messaging spend depending on volume and carrier mix.