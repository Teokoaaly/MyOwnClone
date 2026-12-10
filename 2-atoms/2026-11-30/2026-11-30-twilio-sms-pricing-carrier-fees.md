---
id: 2026-11-30-twilio-sms-pricing-carrier-fees
type: pricing
certainty: solid
sources: [sources/2026-11-30-twilio-sms-pricing.md]
links: ["[[2026-11-30-twilio-sms-pricing-phone-number-types]]", "[[2026-1103-mms-inbound-0-0165-y-0-02-en-toll-free.md]]"]
---

## Claim

Twilio applies additional carrier fees per message based on the destination country and carrier, with rates varying by carrier and message type: for long codes, AT&T charges $0.0035 SMS outbound, T-Mobile $0.0045 SMS outbound, Verizon $0.005 SMS outbound, US Cellular $0.005 SMS outbound, and all other carriers $0.0042 SMS outbound; similar per-carrier rates apply for SMS inbound and MMS outbound/inbound, with T-Mobile charging the lowest SMS inbound rate at $0.0025 and Verizon not listing an inbound rate; MMS outbound carrier fees range from $0.007 (Verizon) to $0.01 (T-Mobile, US Cellular, all other carriers).

## Why It Matters

Carrier fees can increase the effective cost per message by $0.0025–$0.0050 for SMS and $0.007–$0.01 for MMS beyond the base Twilio rate, making the total cost per message higher than the base rate alone — especially for high-volume senders who must factor these passthrough fees into budgeting. The variation by carrier means that routes through some networks (e.g., T-Mobile) are cheaper for inbound SMS than others (e.g., Verizon has no listed inbound rate, implying different handling), and outbound MMS always adds at least $0.007–$0.01 per message on top of the base $0.022 rate.

## Nota de verificación

Tarifas de carrier fees extraídas de la sección de carrier fees en la captura de Twilio SMS pricing del 30 de noviembre de 2026. Las tasas por carrier son consistentes con patrones observados en capturas previas del 1, 3 y 5 de noviembre de 2026, confirmando estabilidad de los cargos passthrough.
