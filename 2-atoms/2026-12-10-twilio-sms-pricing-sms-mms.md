---
id: 2026-12-10-twilio-sms-pricing-sms-mms
type: atom
certainty: solid
sources: [sources/2026-12-10-twilio-sms-pricing.md]
links: [["2026-12-10-twilio-sms-pricing"]]
---
## Claim

**SMS vs MMS pricing comparison**: SMS is billed per 160-character segment at $0.0083/segment. MMS is billed at a flat rate of $0.022 per message (outbound) or $0.0165 (inbound long codes/$0.02 toll-free inbound), allowing up to 5 MB media attachments and up to 1,600 characters of text without triggering multi-segment billing.

## Why It Matters

The choice between SMS and MMS has significant cost implications. SMS at $0.0083 per 160-character segment is substantially cheaper than MMS at $0.022 per message for media-containing messages. However, SMS has strict character limits (160 characters for standard GSM-7, 70 for Unicode) and requires multi-segment billing for longer messages. MMS allows up to 1,600 characters and media attachments up to 5 MB at a flat rate, but at more than 2.5x the per-message cost. For text-only messages under 160 characters, SMS is the cost-effective choice. For messages requiring media or longer text, MMS may be more economical than sending multiple SMS segments.

## Frictions

> SMS at $0.0083/segment vs MMS at $0.022/message means MMS costs 2.65x more for equivalent content, yet SMS requires splitting messages over 160 characters into multiple segments, which can make the cost comparison context-dependent.

> MMS flat rate of $0.022 includes up to 1,600 characters and media attachments up to 5 MB, but carrier fees on top of the base rate can further increase the effective cost, especially on networks like Verizon where MMS carrier fees may differ from SMS rates.

[[FRICTION>
> MMS base rate is 2.65x SMS, but multi-segment SMS billing for long messages can narrow or reverse the cost advantage depending on message length.
</friction>