---
id: 2026-11-11-twilio-sms-pricing-carrier-fees
type: atom
certainty: solid
sources: [sources/2026-11-11-twilio-sms-pricing.md]
links: ["[[2026-11-11-twilio-sms-pricing-base-rate]]", "[[2026-11-09-twilio-sms-pricing-phone-numbers]]"]
---

## Claim

Carrier passthrough fees per message vary by carrier and number type, with AT&T charging $0.0035 for long code outbound SMS, T-Mobile $0.0045, Verizon $0.005, US Cellular $0.005, and "all other carriers" $0.0042; toll-free outbound SMS fees follow the same pattern (AT&T $0.0035, T-Mobile $0.0045, Verizon $0.005, US Cellular $0.0045, all others $0.0042); short code outbound SMS fees are lower, with AT&T $0.0035, T-Mobile $0.0045, Verizon $0.005, US Cellular $0.0045, and group-specific rates for Other-A Group ($0.0025) and Other-B Group ($0.0042).

## Why It Matters

Carrier fees can double or triple the total message cost beyond the $0.0083 base segment rate. For high-volume senders, the choice of carrier directly impacts margins — T-Mobile's $0.0045 per-message fee on top of the base rate represents a 54% surcharge, while Verizon's $0.005 represents a 60% surcharge. The group-based short code pricing ($0.0025 for Group A carriers) can reduce carrier fees by up to 44% compared to the "all other carriers" rate ($0.0042), making carrier selection a material cost optimization lever for large-scale messaging operations.

[[2026-11-11-twilio-sms-pricing-base-rate]] establishes the base segment rate that these fees are applied on top of. [[2026-11-09-twilio-sms-pricing-phone-numbers]] documents the number-type distinctions (long code vs toll-free vs short code) that determine which carrier fee schedule applies.