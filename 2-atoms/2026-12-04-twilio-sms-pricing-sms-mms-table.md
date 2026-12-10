---
id: 2026-12-04-twilio-sms-pricing-sms-mms-table
type: atom
certainty: tentative
sources: [sources/2026-12-04-twilio-sms-pricing.md]
links: ["[[2026-12-04-twilio-sms-pricing-base-rate]]", "[[2026-11-07-twilio-sms-pricing-sms-mms-table]]", "[[2026-12-03-twilio-sms-pricing]]"]
---
## Claim

SMS/MMS pricing in the US varies by phone number type and message direction, with the following per-segment or per-message rates: Long codes charge $0.0083 per 160-character segment for SMS outbound/inbound and $0.022 outbound / $0.0165 inbound for MMS. Toll-free numbers share the same $0.0083 SMS rate but MMS costs $0.022 outbound and $0.0200 inbound. Short codes cost $0.0083 per SMS segment in both directions, with MMS at $0.022 outbound and $0.0165 inbound. Short codes FTEU carry a premium rate of $0.0500 per SMS segment and $0.1000 per MMS message in both directions. Text messages are charged per segment; MMS is billed at a flat rate allowing media attachments up to 5 MB and up to 1,600 characters of text without triggering multi-segment billing.

## Why It Matters

The pricing table reveals that the seemingly simple $0.0083/segment rate is just the starting point. Short codes FTEU at $0.0500/segment—6× the base rate—dramatically increase costs for high-throughput senders. Even at the base rate, carrier fees add $0.0025–$0.005 per message on long codes, and $0.0025–$0.0042 on short codes, making the effective cost $0.0118–$0.0133 per segment on long codes. The MMS flat-rate pricing ($0.022 outbound, $0.0165–$0.0200 inbound) is advantageous for media-heavy campaigns since it covers up to 5 MB and 1,600 characters without per-segment charges, but for text-only messages under 160 characters, SMS per-segment billing may be cheaper. The short codes FTEU tier at $0.0500/segment is relevant only for high-volume enterprise senders who qualify for the FTEU (Fixed Term Engagement Unit) designation, as standard short codes remain at $0.0083/segment. This granularity matters for cost optimization: matching message type and number type to the campaign volume and content type can reduce per-message costs by 40–80% compared to default long-code pricing.

[[2026-12-04-twilio-sms-pricing-base-rate]]
[[2026-12-04-twilio-sms-pricing-features-and-fees]]