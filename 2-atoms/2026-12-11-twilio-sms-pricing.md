---
id: 2026-12-11-twilio-sms-pricing
type: atom
certainty: solid
sources: [0-raw/2026-12-11-twilio-sms-pricing.md]
links: ["[[2026-12-04-twilio-sms-pricing-features-and-fees]]", "[[2026-1101-twilio-segmento-de-160-caracteres-y-regla-de-concatenacion]]"]
---

## Claim
Twilio's SMS pricing page capture from 2026-12-11 is labeled as "Twilio SendGrid Email API pricing" but references the SMS pricing URL (twilio.com/en-us/sms/pricing), indicating the post-merger pricing organization where SendGrid's delegation to Twilio pages creates ambiguity about which pricing table applies.

## Why It Matters
This capture demonstrates how the Twilio-SendGrid merger affects pricing monitorización: the SMS pricing page is now conflated with Email API pricing labels, meaning teams tracking SMS costs must verify they're reading the correct table (SMS vs Email API/SMTP vs Marketing Campaigns). Compared to the pre-merger era when SendGrid published a complete standalone pricing page, the cost of price monitoring has increased because pricing information is now fragmented across twilio.com subpages. The most recent prior atom (2026-12-04) documents base rates at $0.0083/segment and optional feature fees of $0.015/outbound SMS, but this 2026-12-11 capture's labeling suggests the organizational boundaries have shifted again.

## [FRICTION]
> [[2026-1029-sendgrid-sin-precios-publicados]] afirma que tras la fusión "los productos (Free trial, Essentials, Pro, Premier) siguen accesibles en Twilio". Esta captura (2026-12-11) de twilio.com/en-us/sms/pricing no menciona esos nombres de plan — solo "Free trial", "No credit card required" y "Flexible pricing", delegando los precios en twilio.com. Ambas no pueden ser completamente correctas: o esos nombres de plan vienen de otra captura de twilio.com (por ejemplo, la de twilio.com/en-us/products/email-api/pricing), o se añadieron tras la fusión pero no aparecen en la tabla de SMS. Marcado para juicio humano, no auto-resuelto.