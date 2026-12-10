---
id: 2026-1130-workos-radar-pricing
type: atom
certainty: solid
sources: [sources/2026-11-30-workos-pricing.md]
links: ["[[2026-1130-workos-audit-logs-pricing]]", "[[2026-1130-workos-1m-free-mau]]"]
---
## Claim

**WorkOS Radar pricing** is free for the first 1,000 checks per month, then $100 / mo per 50K checks, offering real-time protection against bots, fraud, and abuse with volume pricing that scales with detection volume. The first 1,000 checks are free, and beyond that, pricing is $100 / mo per 50K checks, scaling from 1K up to 2.5M+ checks per month.

## Why It Matters

The free 1K checks per month lowers the barrier to adding bot and fraud protection, while the $100 per 50K checks tier ensures cost scales with actual threat detection volume. Teams starting with minimal traffic can use Radar free, and as their exposure grows, costs increase linearly with the number of malicious checks detected. The slider interface scales up to 2.5M+ checks, indicating the plan covers enterprise-scale abuse scenarios, though teams exceeding this volume need to "Schedule a call" for custom pricing.

## [FRICTION]

> [[2026-1130-workos-audit-logs-pricing]] charges $99 / mo per million events stored, while this atom offers $100 / mo per 50K checks. Both are WorkOS security products with usage-based pricing, but they measure different things: Audit Logs counts stored events, Radar counts malicious checks. The friction: converting between units is not straightforward — a team detecting 1M malicious checks per month would pay $200 for Radar (4 × 50K tiers) vs. $99 for Audit Logs if storing 1M events, making direct cost comparison dependent on the ratio of checks to events, which is not publicly defined.