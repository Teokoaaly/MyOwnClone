---
id: 2026-12-05-clerk-sms-pricing
type: atom
certainty: solid
sources: [sources/2026-12-05-clerk-pricing.md]
links: [[2026-12-02-clerk-pro-plan], [2026-11-30-clerk-protect-brute-force]]
---
## Claim

Clerk SMS authentication pricing is $0.01 per SMS for US and Canada, with international SMS charged at market rate. The Hobby plan does not include SMS codes (marked "Not included" in the table), while Pro and Business plans include SMS Authentication available, with per-SMS fees applying beyond any included quota. The pricing structure applies per application, and international rates vary by country and carrier.

## Why It Matters

Applications with international user bases need to budget for variable SMS costs that can accumulate quickly at scale. A consumer app with 10,000 international sign-ups per month could incur $300–$600+ in SMS charges depending on target countries, which may outweigh the base plan cost. The distinction between included and per-SMS pricing also affects feature gating decisions — whether to require SMS 2FA for all users or offer it as an optional flow.

---