---
id: 2026-1106-workos-radar-pricing
type: atom
certainty: solid
sources: [sources/2026-11-06-workos-pricing.md]
links: ["[[2026-1103-workos-radar-primeros-1000-checks-gratis]]", "[[2026-1031-workos-authkit-primer-millon-de-mau-gratis]]"]
---
## Claim
**Radar** provides realtime protection against bots, fraud, and abuse, billed per check volume. Pricing structure:
- First 1,000 checks per month: Free
- $100 / mo per 50,000 additional checks (i.e., $0.002 per check at the 50K threshold)
- Check volume slider scales from 1K to 2.5M+ checks per month
- No monthly minimum beyond the included 1K checks

The pricing is a pure consumption model without a base monthly fee — cost is driven entirely by check volume. At 50K checks/month, the effective cost is $0.002 per check; at 100K checks/month, $0.004 per check, etc.

## Why It Matters
For products with user authentication flows (signups, logins), Radar's cost is directly proportional to traffic volume. For MyOwnClone, with an estimated 10K logins/month avoidance scenario for abuse prevention, the cost would be approximately $200/mo (10K × $0.02, well within the free 1K tier if checks are only login-related; but if checking all signups plus logins, it could exceed 1K and incur costs). The free 1K checks/mo covers typical beta-stage traffic, but production workloads with meaningful login/signup volumes will likely incur costs once monthly checks surpass 1K. The $0.002/check rate at the 50K threshold is the reference point for cost projection.

## [FRICTION]
> The page publishes prices only up to the 2.5M+ check slider maximum, beyond which "Need a plan that fits your scale? Schedule a call" applies — meaning no auto-servicing price exists for very high-volume users. The cost per check at volumes above 2.5M is unspecified, creating a pricing black box for products with heavy authentication traffic. Additionally, it is unclear whether "checks" count unique checks or total checks (including retries), and whether the 1K free tier resets monthly or per billing cycle.

---