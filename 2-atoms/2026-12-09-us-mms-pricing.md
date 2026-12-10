---
id: 2026-12-09-us-mms-pricing
type: atom
certainty: solid
sources: [sources/2026-12-09-us.md]
links: ["[[2026-1022-costes-por-categoria-tenant]]", "[[myownclone]]"]
---
## Claim
MMS is billed at a flat rate rather than per-segment: Outbound MMS costs $0.022 per message across long codes, toll-free, and short codes. Inbound MMS costs $0.0165 per message for long codes and short codes, and $0.02 per message for toll-free numbers. MMS supports up to 1,600 characters of text and media attachments up to 5 MB without triggering multi-segment SMS billing.

## Why It Matters
For messages requiring media (images, audio, longer text), MMS may be more cost-effective than multi-segment SMS. A 3-segment SMS (>480 characters) costs $0.0249 ($0.0083 × 3), while a single MMS message costs $0.022 and carries up to 1,600 characters plus media. However, for pure text under 160 characters, SMS at $0.0083 is dramatically cheaper. The character limit and media capability are the deciding factors, not just the listed price.

## [FRICTION]
> [[2026-12-09-us-sms-base-rate]] defines SMS at $0.0083/segment with 160-character limit. [[2026-12-09-us-mms-pricing]] sets MMS flat rate at $0.022/message with 1600-char limit. Messages between 161-480 characters require 2-3 SMS segments ($0.0166-$0.0249), making MMS cost-competitive in this range. However, MMS does not fragment into segments for character counting — it charges one flat fee regardless of text length within the 1600-char limit. Users counting characters precisely may overestimate SMS costs or underestimate MMS capacity, leading to unexpected billing when messages exceed segment boundaries.