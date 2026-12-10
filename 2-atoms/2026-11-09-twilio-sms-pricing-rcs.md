---
id: 2026-11-09-twilio-sms-pricing-rcs
type: atom
certainty: solid
sources: [raw/articles/2026-11-09-www-twilio-com-en-us-sms-pricing.md]
links: []
---
## Claim

Twilio RCS pricing follows a pay-as-you-go model based on destination and message type:

- **RCS Rich Outbound**: $0.0083 per message
- **RCS Rich Inbound**: $0.0083 per message
- **RCS Rich Media Outbound**: $0.022 per message
- **RCS Rich Media Inbound**: $0.0165 per message

RCS Rich text messages are charged per segment. RCS Rich Media is charged per message (not per segment).

## Why It Matters

RCS introduces rich media capabilities (images, video, interactive elements) with a different pricing structure than SMS. Media messages cost 2.65x more than rich text. Per-segment charging for text means long messages accumulate multiple charges, similar to SMS segment economics.

## [FRICTION]

The page labels RCS Rich Media as charged "per message" while Rich Text is charged "per segment" — this inconsistency makes it difficult to compare cost structures directly between SMS (per-segment) and RCS (mixed per-message/per-segment) without understanding the underlying character limits and media boundaries that determine when a segment ends and a new message begins.