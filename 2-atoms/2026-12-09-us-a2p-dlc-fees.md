---
id: 2026-12-09-us-a2p-dlc-fees
type: atom
certainty: solid
sources: [sources/2026-12-09-us.md]
links: ["[[2026-1022-costes-por-categoria-tenant]]", "[[2026-1022-platform-admin-tenants-costes-mrr]]"]
---
## Claim
US A2P 10DLC (Application-to-Person 10-Digit Long Code) senders are subject to carrier registration onboarding fees. Additionally, a failed message processing fee of $0.001 per message applies only to messages that terminate in a "Failed" status. These fees are passed through from carriers without markup by Twilio.

## Why It Matters
A2P 10DLC registration is mandatory for application-to-person messaging in the US. Onboarding fees (not specified in this capture but typically $5-$19 per campaign) are upfront compliance costs that must be budgeted before sending any messages. The $0.001 per-failed-message fee, while small per instance, can add up significantly at scale — 1% failure rate on 1M messages = $100 in failed-message fees monthly. Organizations must factor both compliance onboarding costs and potential failure fees into SMS budget models, particularly for mission-critical or high-volume campaigns where even small per-message fees materialize into substantial amounts.

## [FRICTION]
> [[2026-12-09-us-carrier-fees]] documents per-carrier fees that add $0.0035-$0.0062 per message. At 1M messages/month, those carrier fees total $3,500-$6,200. The $0.001 failed-message fee on top of that represents an additional cost layer. If the failure rate is 0.5%, that's $5,000/month in failed-message fees — exceeding the base SMS cost at $0.0083/segment for 1M messages ($8,300). However, if messages are mostly successful, the failed-message fee is a minor add-on. The friction arises because carriers don't publicly disclose failure rate benchmarks, making it difficult for senders to predict whether this fee will be a rounding error or a budget item comparable to carrier fees themselves.