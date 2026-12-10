---
id: 2026-11-09-twilio-sms-pricing-carrier-fees
type: atom
certainty: solid
sources: [raw/articles/2026-11-09-www-twilio-com-en-us-sms-pricing.md]
links: []
---
## Claim

Twilio applies additional carrier fees per message, varying by carrier and message type (SMS/MMS, inbound/outbound):

**Long code carrier fees per carrier:**
- AT&T: $0.0035 SMS outbound/inbound, $0.009 MMS outbound/inbound
- T-Mobile: $0.0045 SMS outbound, $0.0025 SMS inbound, $0.01 MMS outbound/inbound
- Verizon: $0.005 SMS outbound, $0.007 MMS outbound
- US Cellular: $0.005 SMS outbound/inbound, $0.01 MMS outbound/inbound
- All other carriers: $0.0042 SMS outbound/inbound, $0.01 MMS outbound

**Toll-free carrier fees per carrier:** Same structure as long codes (AT&T $0.0035, T-Mobile $0.0045/$0.0025, Verizon $0.005, US Cellular $0.0045, All others $0.0042).

**Short code carrier fees per carrier:**
- AT&T: $0.0035 SMS outbound/inbound, $0.009 MMS outbound/inbound
- T-Mobile: $0.0045 SMS outbound, $0.0025 SMS inbound, $0.01 MMS outbound/inbound
- Verizon: $0.005 SMS outbound, $0.007 MMS outbound
- US Cellular: $0.0045 SMS outbound/inbound, $0.01 MMS outbound/inbound
- Other - Group A: $0.0025 SMS outbound only
- Other - Group B: $0.0042 SMS outbound only

FTEU short code carrier fees:
- AT&T, T-Mobile, Verizon: $0.02 SMS outbound only

*Text messages are charged per segment across all carrier fee categories.*

## Why It Matters

Carrier fees can add 0.25¢ to 2¢ per message, which represents a 3-24% surcharge on base SMS rates. The "All other carriers" category and Group A/B distinctions hide per-carrier variability that affects cost predictability for global messaging. FTEU fees ($0.02) are 2.4x higher than standard short code base rates.

## [FRICTION]

The carrier fee tables use inconsistent row labels — some carriers appear in multiple tables (AT&T, T-Mobile, Verizon, US Cellular) with identical rates, while others are fragmented across "All other carriers," "Other - Group A," and "Other - Group B" with no clear mapping logic. US Cellular has different rates for SMS outbound vs inbound in some tables but not others. The FTEU short code fees ($0.02) are listed separately without connecting them to the standard short code rate structure, creating a gap in cost modeling.