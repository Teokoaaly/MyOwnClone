---
id: 2026-12-04-twilio-sms-pricing-base-rate
type: atom
certainty: tentative
sources: [sources/2026-12-04-twilio-sms-pricing.md]
links: ["[[2026-1101-twilio-sms-base-0-0083-por-segmento-de-160-caracteres]]", "[[2026-12-03-twilio-sms-pricing]]"]
---
## Claim

The base SMS rate in the US is $0.0083 per 160-character segment, applicable across long codes, toll-free numbers, and short codes for outbound messages. This base rate does not include carrier fees, optional add-on features, or per-message processing charges.

## Why It Matters

The $0.0083/segment rate is the foundational cost unit for all Twilio SMS pricing, but the effective cost per message varies significantly by carrier and number type. AT&T adds $0.0035, T-Mobile $0.0045, Verizon $0.005, and US Cellular $0.005 per message on long codes, pushing totals to $0.0118–$0.0133 per segment. For budgeting purposes, this base rate must be combined with carrier fees (range $0.0025–$0.005 per message depending on carrier and number type), optional feature add-ons ($0.015/SMS for Engagement Suite and Compliance Toolkit), and the $0.001 per-failure processing fee. The source itself notes *"Prices may change from time to time without notice and additional carrier fees may apply,"* introducing uncertainty for long-term cost planning. Understanding this base rate is essential before layering on the variable costs that determine the true per-message expense.

[[2026-12-04-twilio-sms-pricing-sms-mms-table]]
[[2026-12-04-twilio-sms-pricing-features-and-fees]]