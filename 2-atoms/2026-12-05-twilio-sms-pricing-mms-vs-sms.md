---
id: 2026-12-05-twilio-sms-pricing-mms-vs-sms
type: atom
certainty: tentative
sources: [sources/2026-12-05-twilio-sms-pricing.md]
links: ["[[2026-12-04-twilio-sms-pricing-sms-mms-table]]", "[[2026-11-07-twilio-sms-pricing-sms-mms-table]]"]
---
## Claim

SMS is billed per 160-character segment, while MMS is billed at a flat rate that allows for media attachments (up to 5 MB) and up to 1,600 characters of text without triggering multi-segment billing. Outbound MMS in the US costs $0.022 per message across long codes, toll-free, and short codes. Inbound MMS costs $0.0165 per message for long codes and short codes, and $0.02 per message for toll-free numbers. Additional carrier fees may apply. Text messages are charged per segment; MMS is billed at a flat rate allowing media attachments up to 5 MB and up to 1,600 characters of text without triggering multi-segment billing.

## Why It Matters

The fundamental billing difference between SMS and MMS has significant cost implications for campaign design. SMS per-segment billing means messages longer than 160 characters (or containing certain characters like emojis) incur multi-segment charges, potentially costing 2-3× the base rate. MMS flat-rate billing of $0.022 outbound covers up to 5 MB of media and 1,600 characters of text without additional per-segment charges, making it cost-effective for media-heavy messages. However, for text-only messages under 160 characters, SMS per-segment billing at $0.0083/segment is substantially cheaper than MMS's $0.022 flat rate. The inbound MMS rate differential ($0.0165 for long codes/short codes vs $0.020 for toll-free) also matters for applications receiving high volumes of MMS responses. Choosing between SMS and MMS should balance content type (text vs media), message length, and budget constraints.