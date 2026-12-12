---
id: 2026-12-10-twilio-sms-pricing
type: atom
certainty: solid
sources: [sources/2026-12-10-twilio-sms-pricing.md]
links: [["2026-12-10-twilio-sms-pricing-base-rate", "2026-12-10-twilio-sms-pricing-phone-numbers", "2026-12-10-twilio-sms-pricing-carrier-fees", "2026-12-10-twilio-sms-pricing-features", "2026-12-10-twilio-sms-pricing-sms-mms", "2026-12-10-twilio-sms-pricing-rcs", "2026-12-10-twilio-sms-pricing-a2p-10dlc"]
]
---
## Claim

**Twilio SMS pricing in the US**: Base rate of $0.0083 per 16-character segment for outbound SMS on long codes, toll-free numbers, and short codes. Carrier fees vary significantly by network operator and can more than double the effective per-message cost. Optional add-ons (Engagement Suite, Compliance Toolkit) cost $0.015 per outbound SMS. Failed messages incur a $0.001 processing fee. A2P 10DLC registration adds onboarding fees and compliance requirements.

## Why It Matters

The $0.0083 base rate is misleading without accounting for carrier passthrough fees, which vary by carrier (AT&T $0.0035, T-Mobile $0.0045, Verizon $0.005 outbound, US Cellular $0.005 outbound). On long codes, AT&T's $0.0035 carrier fee increases the per-segment cost by 42% to $0.0118, while Verizon's $0.005 fee pushes it to $0.0133 (60% increase). For MMS, carrier fees can double the per-message cost from $0.022 to $0.031–$0.032 on long codes. businesses must account for these variable carrier fees when budgeting SMS/MMS campaigns, as the effective cost per message can vary significantly depending on the recipient's carrier network. Short codes FTEU (free to end user) cost $0.05 per message—6x the base SMS rate—making them suitable only for specific use cases where the "free to user" value justifies the premium. Optional features like the Engagement Suite (link shortening, click tracking, scheduling) at $0.015 per message and the Compliance Toolkit at $0.015 per message add another 50% on top of base + carrier costs. A $0.001 per-message processing fee applies to messages terminating in "Failed" status, which can accumulate quickly in high-volume campaigns.

[[FRICTION>
> The base $0.0083/segment rate does not include carrier fees, which vary by operator and can increase effective costs by 42-60% on long codes. Users budgeting only the base rate will underestimate actual messaging costs.

> Short codes FTEU at $0.05/message is 6x the base SMS rate of $0.0083, creating a significant cost premium for use cases that can leverage the "free to end user" benefit.

> Optional add-ons (Engagement Suite at $0.015, Compliance Toolkit at $0.015 per outbound SMS) represent a 50% surcharge on the base $0.0083 rate, plus any applicable carrier fees, increasing the true cost of outbound messages.

> A $0.001 per-message processing fee on failed terminations can accumulate substantially in high-volume campaigns without obvious visibility in the base pricing display.

> A2P 10DLC registration onboarding fees and requirements add operational overhead and upfront costs that are not immediately apparent when reviewing the pay-as-you-go pricing page.
</friction>

## Phone Number Types and Base Rates

| Phone Number Type | SMS Outbound | SMS Inbound | MMS Outbound | MMS Inbound |
|---|---|---|---|---|
| Long codes | $0.0083 | $0.0083 | $0.022 | $0.0165 |
| Toll-free numbers | $0.0083 | $0.0083 | $0.022 | $0.0200 |
| Short codes | $0.0083 | $0.0083 | $0.0220 | $0.0165 |
| Short codes FTEU | $0.0500 | $0.0500 | $0.1000 | $0.1000 |

## Carrier Fees by Network (per message)

### Long code carriers

| Carrier | SMS Outbound | SMS Inbound | MMS Outbound | MMS Inbound |
|---|---|---|---|---|
| AT&T | $0.0035 | $0.0035 | $0.009 | $0.009 |
| T-Mobile | $0.0045 | $0.0025 | $0.01 | $0.01 |
| Verizon | $0.005 | $0 | $0.007 | $0 |
| US Cellular | $0.005 | $0.0025 | $0.01 | $0.01 |
| All other carriers | $0.0042 | $0 | $0.01 | $0 |

### Toll-free carriers

| Carrier | SMS Outbound | SMS Inbound | MMS Outbound | MMS Inbound |
|---|---|---|---|---|
| AT&T | $0.0035 | $0.0035 | $0.009 | $0.009 |
| T-Mobile | $0.0045 | $0.0025 | $0.01 | $0.01 |
| Verizon | $0.005 | $0 | $0.007 | $0 |
| US Cellular | $0.0045 | $0.0025 | $0.01 | $0.01 |
| All other carriers | $0.0042 | $0 | $0.01 | $0 |

### Short code carriers

| Carrier | SMS Outbound | SMS Inbound | MMS Outbound | MMS Inbound |
|---|---|---|---|---|
| AT&T | $0.0035 | $0.0035 | $0.009 | $0.009 |
| T-Mobile | $0.0045 | $0.0025 | $0.01 | $0.01 |
| Verizon | $0.005 | $0 | $0.007 | $0 |
| US Cellular | $0.0045 | $0.0025 | $0.01 | $0.01 |
| Other - Group A | $0.0025 | $0 | | |
| Other - Group B | $0.0042 | $0 | | |

## SMS vs MMS

The base rate to send or receive standard outbound or inbound SMS segments in the US is $0.0083 per 160-character segment across long codes, toll-free numbers, and short codes. Additional carrier fees apply depending on the destination and mobile network operator.

SMS is billed per 160-character segment. MMS is billed at a flat rate that allows for media attachments (up to 5 MB) and up to 1,600 characters of text without triggering multi-segment billing. Outbound MMS in the US costs $0.022 per message across long codes, toll-free, and short codes. Inbound MMS costs $0.0165 per message for long codes and short codes, and $0.02 per message for toll-free numbers. Additional carrier fees may apply.

## How US Carrier Passthrough Fees and A2P 10DLC Registration Fees Work

US mobile carriers apply additional per-message carrier fees automatically based on the destination network (for example, AT&T charges $0.0035 for outbound SMS, while T-Mobile charges $0.0045). Additionally, US A2P 10DLC and RCS senders are subject to carrier registration onboarding fees. Twilio passes the fees through so you know exactly what you're paying, without increasing the price charged by the carriers.

Optional SMS features are billed as add-ons: the Engagement Suite (link shortening, click tracking, and scheduling) costs $0.015 per outbound SMS (with the first 1,000 free monthly), and the Compliance Toolkit costs $0.015 per outbound SMS. A processing fee of $0.001 is applied per message that terminates in a "Failed" status.

## RCS Pricing

RCS pricing is based on the destination and type of message being sent, with the same pay-as-you-go model. RCS Rich Outbound and RCS Rich Inbound cost $0.0083 per segment, same as SMS. RCS Rich Media Outbound costs $0.022 per message, and RCS Rich Media Inbound costs $0.0165 per message. Carrier fees for RCS vary by operator (AT&T $0.0045 outbound, T-Mobile $0.0025 inbound, Verizon $0.005 outbound, US Cellular $0.0025 inbound, All other carriers $0.0045 outbound/$0.0045 inbound). RCS senders launching on US carriers are subject to carrier onboarding fees.

## Engagement Suite and Compliance Toolkit

| Feature | SMS Outbound | SMS Inbound |
|---|---|---|
| Engagement Suite (link shortening/click tracking and message scheduling) | $0.015 First 1,000 are free monthly | — |
| Compliance Toolkit (AI to proactively address possible non-compliant SMS) | $0.015 | — |

* Prices may change from time to time without notice.