---
id: 2026-12-08-twilio-sms-pricing-carrier-fees
type: atom
certainty: tentative
sources: [sources/2026-12-08-twilio-sms-pricing.md]
links: ["[[2026-12-03-twilio-sms-pricing]]"]
---

## Claim

US mobile carriers apply additional per-message carrier fees automatically based on the end-user's destination and carrier. Long code carrier fees: AT&T $0.0035 outbound/inbound, T-Mobile $0.0045 outbound/$0.0025 inbound, Verizon $0.005 outbound (no inbound listed), US Cellular $0.005 outbound/$0.0025 inbound. All other carriers: $0.0042 outbound (no inbound listed). Toll-free carrier fees: AT&T $0.0035 outbound/inbound, T-Mobile $0.0045 outbound/$0.0025 inbound, Verizon $0.005 outbound (no inbound listed), US Cellular $0.0045 outbound/$0.0025 inbound. All other carriers: $0.0042 outbound (no inbound listed). Short code carrier fees: AT&T $0.0035 outbound/inbound, T-Mobile $0.0045 outbound/$0.0025 inbound, Verizon $0.005 outbound (no inbound listed), US Cellular $0.0045 outbound (no inbound listed). Other - Group A: $0.0025 outbound (no inbound listed). Other - Group B: $0.0042 outbound (no inbound listed). MMS carrier fees: Long code AT&T $0.009 outbound/inbound, T-Mobile $0.01 outbound/inbound, Verizon $0.007 outbound (no inbound listed), US Cellular $0.01 outbound/inbound. Toll-free MMS: AT&T $0.009 outbound/inbound, T-Mobile $0.01 outbound/inbound, Verizon $0.007 outbound (no inbound listed), US Cellular $0.01 outbound/inbound. Short code MMS: AT&T $0.009 outbound/inbound, T-Mobile $0.01 outbound/inbound, Verizon $0.007 outbound (no inbound listed), US Cellular $0.01 outbound/inbound.

## Why It Matters

Carrier fees represent a significant layer on top of Twilio's base $0.0083/segment rate. On long codes, AT&T's $0.0035 fee increases the per-segment cost by 42% to $0.0118, while Verizon's $0.005 fee pushes it to $0.0133. T-Mobile's lower inbound fee of $0.0025 reduces costs for inbound messaging relative to outbound. For MMS, carrier fees can double the per-message cost from $0.022 to $0.031–$0.032 on long codes. These fees are automatically applied by carriers and passed through by Twilio without margin, meaning the listed amounts are the exact carrier charges. Businesses must account for these variable carrier fees when budgeting SMS/MMS campaigns, as the effective cost per message can vary significantly depending on the recipient's carrier network.

[[2026-12-08-twilio-sms-pricing-sms-mms-table]]
[[2026-12-08-twilio-sms-pricing-rcs]]
[[2026-12-08-twilio-sms-pricing-features-and-fees]]