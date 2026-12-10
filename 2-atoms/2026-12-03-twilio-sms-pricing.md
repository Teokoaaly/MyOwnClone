---
id: 2026-12-03-twilio-sms-pricing
type: atom
certainty: solid
sources: [sources/2026-12-03-twilio-sms-pricing.md]
links: ["[[2026-1101-twilio-sms-base-0-0083-por-segmento-de-160-caracteres]]", "[[2026-1101-twilio-cargos-de-operador-por-sms-y-costo-real-por-mensaje]]"]
---
## Claim

Twilio SMS pricing in the US is usage-based and pay-as-you-go, with the base rate of $0.0083 per 160-character segment across long codes, toll-free numbers, and short codes. Message cost varies by phone number type (long code, toll-free, short code, or short code FTEU) and message type (SMS or MMS). MMS outbound costs $0.022 per message and inbound $0.0165 (long codes/short codes) or $0.02 (toll-free) across US carriers. RCS charges the same base rate of $0.0083 per segment plus carrier fees. Optional add-on features include the Engagement Suite ($0.015 per outbound SMS, first 1,000 free monthly) and the Compliance Toolkit ($0.015 per outbound SMS). A processing fee of $0.001 applies per message that terminates in a "Failed" status. All carrier fees are passed through by Twilio without margin. Prices may change from time to time without notice and additional carrier fees may apply.

## Why It Matters

The base rate of $0.0083 per segment is the foundation, but the effective cost per SMS varies significantly by carrier and number type: AT&T adds $0.0035, T-Mobile $0.0045, Verizon $0.005, and US Cellular $0.005 per message on long codes, pushing the total to $0.0118–$0.0133 per segment. On short codes, Group A carriers charge $0.0025 and Group B $0.0042 additional, while FTEU short codes carry a $0.05 per-message fee. Toll-free numbers have mixed carrier fees (US Cellular $0.0045, others $0.0035–$0.0045). For high-volume senders, even a 0.1% failure rate compounds with the $0.001 per-failure fee and optional feature add-ons ($0.015/SMS each for Engagement Suite and Compliance Toolkit), making cost prediction non-trivial. A2P 10DLC registration fees ($500–$1,500) and RCS sender onboarding fees ($290) represent upfront costs separate from per-message pricing. The source itself notes *"Prices may change from time to time without notice and additional carrier fees may apply,"* introducing uncertainty for long-term budgeting. Engagement Suite and Compliance Toolkit costs compound per-message and can combine with the failure fee in real-world usage, so the full cost chain — base rate + carrier fee + optional features + failure fee — must be modeled before budgeting SMS campaigns.

## [FRICTION]

- **Carrier fee variability**: The same Twilio base rate maps to different effective costs depending on the carrier ($0.0035–$0.005 on long codes, $0.0025–$0.0042 on short codes). The page does not publish a unified effective rate, requiring manual summation.
- **A2P 10DLC registration barrier**: Upfront onboarding fees ($500–$1,500) and the registration process itself can delay campaign go-live, particularly for enterprises transitioning from P2P A2P messaging.
- **RCS sender onboarding**: $290 fee applies on top of the $0.0083 base rate, with the same carrier fee layering as SMS.
- **Optional feature compounding**: Engagement Suite ($0.015/SMS) and Compliance Toolkit ($0.015/SMS) both accumulate per-message and can compound with the $0.001 failed-message fee in real-world usage.
- **Pricing stability disclaimer**: The source itself notes *"Prices may change from time to time without notice and additional carrier fees may apply,"* introducing uncertainty for long-term budgeting.