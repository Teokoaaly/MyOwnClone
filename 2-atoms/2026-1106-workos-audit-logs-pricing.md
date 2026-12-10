---
id: 2026-1106-workos-audit-logs-pricing
type: atom
certainty: solid
sources: [sources/2026-11-06-workos-pricing.md]
links: ["[[2026-1103-workos-radar-primeros-1000-checks-gratis]]", "[[2026-1031-workos-authkit-primer-millon-de-mau-gratis]]"]
---
## Claim
**Audit Logs** pricing is based on two dimensions: per SIEM connection and per million events stored monthly. Costs:
- $125 / mo per SIEM connection
- $99 / mo per million events stored (per million events stored)

The first 10 million events appear to be included or have a free tier (the pricing table shows $0 /mo for the base row), with payment required only for events beyond the included threshold. Event retention tiers span from 10 events up to 50M+ events.

## Why It Matters
For compliance-focused enterprises, Audit Logs provide a critical capability (capture and export compliance events) at a predictable cost structure. The per-connection fee means cost scales with the number of SIEM integrations, while the per-million-events fee scales with data volume. For MyOwnClone with a constrained ≤€4/month infrastructure budget, the $99/mo per million events is the binding constraint — even 1M events/month would exceed the budget by ~25x, making selective logging or external retention necessary. The first 10M events appearing free is the only aspect that makes this tractable for low-volume deployments.

## [FRICTION]
> The page does not clearly disclose the "first 10M events free" threshold — the pricing table shows $0 /mo for the base row but the transition point to $99/mo per million is not explicitly marked. This creates uncertainty about whether existing workflows staying under 10M events/month are truly covered or if there are hidden conditions (event type restrictions, retention period limits, etc.). The $99/mo per million events rate also has no published volume discounts, unlike the connection-tiered discounts for SSO/Directory Sync.

---