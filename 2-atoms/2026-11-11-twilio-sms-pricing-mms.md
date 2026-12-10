---
id: 2026-11-11-twilio-sms-pricing-mms
type: atom
certainty: solid
sources: [sources/2026-11-11-twilio-sms-pricing.md]
links: ["[[2026-11-11-twilio-sms-pricing-base-rate]]", "[[2026-11-09-twilio-sms-pricing-sms-mms-table]]"]
---

## Claim

MMS messages in the United States are billed at a flat rate per message rather than per 160-character segment: outbound MMS costs $0.022 per message and inbound MMS costs $0.0165 per message for long codes and short codes, or $0.02 per message for toll-free numbers, regardless of text length up to 1,600 characters.

## Why It Matters

The flat-rate MMS billing model means that media-containing messages cost exactly $0.022 regardless of whether the text is 1 character or 1,600 characters, as long as it stays within the single-MMS limit. This contrasts with SMS, where a 300-character message triggers a second segment charge ($0.0166 additional). For senders regularly including images or longer text, MMS can be more cost-effective than multi-segment SMS, but the per-message flat rate is 2.65x the per-segment SMS base rate ($0.0083), making pure-text short messages dramatically cheaper via SMS.

[[2026-11-09-twilio-sms-pricing-sms-mms-table]] documents the identical MMS rates across all number types, confirming the flat-rate model is consistent whether using long codes, toll-free, or short codes.

[[2026-11-10-assemblyai-pricing-diarization]]