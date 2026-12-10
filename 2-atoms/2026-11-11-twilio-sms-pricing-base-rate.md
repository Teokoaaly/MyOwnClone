---
id: 2026-11-11-twilio-sms-pricing-base-rate
type: atom
certainty: solid
sources: [sources/2026-11-11-twilio-sms-pricing.md]
links: ["[[2026-11-11-twilio-sms-pricing-phone-numbers]]", "[[2026-11-09-twilio-sms-pricing-carrier-fees]]"]
---

## Claim

The base rate to send or receive standard outbound or inbound SMS segments in the United States is $0.0083 per 160-character segment across long codes, toll-free numbers, and short codes.

## Why It Matters

This $0.0083 per-segment rate is the foundational unit for all Twilio SMS pricing in the US. Because messages longer than 160 GSM-7 characters trigger multi-segment billing, the actual cost per message scales with content length. Carrier fees on top of this base rate can increase total cost by 40-200% depending on the destination mobile network operator, making the per-segment rate the essential starting point for any cost projection.

[[2026-11-09-twilio-sms-pricing-sms-mms-table]] asserts the same base rate across all number types, which simplifies budgeting for mixed sender types but masks the carrier fee variability that affects real-world spend.

[[2026-11-10-assemblyai-pricing-diarization]]