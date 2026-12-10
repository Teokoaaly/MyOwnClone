---
id: 2026-12-01-clerk-sms-pricing
type: atom
certainty: solid
sources: [sources/2026-12-01-clerk-pricing.md]
links: ["[[2026-11-11-clerk-pro-plan]]", "[[2026-11-30-clerk-protect-brute-force]]"]
---

## Claim

Clerk SMS Authentication pricing: US and Canada $0.01 per SMS; international at market rate. Not included in the Hobby plan. Per SMS fees apply in the Pro and Business plans. SMS Authentication is available as an add-on feature.

## Why It Matters

SMS authentication costs are usage-dependent and scale with user adoption. At $0.01 per SMS in North America, a app with 1,000 daily SMS authentications costs approximately $30/month, which can become a significant operating cost at scale. The market-rate international pricing introduces uncertainty for globally distributed user bases. The separation between included features and metered SMS usage reflects Clerk's dual model of free core auth features plus usage-based add-ons.

## [FRICTION]

> SMS Authentication is listed as \"available\" in the Pro plan but the base description does not include pricing per SMS or clarify whether credits are provided. The Protect add-on at $100/mo or $85/mo billed annually includes unlimited impersonations but does not include SMS credits. The relationship between Protect pricing and SMS metering is not explicitly documented, leaving open whether SMS is an separate metered feature or bundled somewhere in the Protect add-on. Compare [[2026-11-30-clerk-protect-brute-force]] which documents Protect pricing but omits SMS.

> [[2026-11-30-clerk-protect-brute-force]] documents Protect pricing ($100/mo or $85/mo billed annually) and unlimited impersonations but does not mention SMS pricing. The 12-01 capture introduces SMS as a separately metered feature at $0.01/SMS (US/CAN) with market rate internationally, but does not clarify if SMS is covered under Protect or is an entirely separate charge. This is a gap in the documented model, not a direct contradiction. Marcado para juicio humano, no auto-resuelto.