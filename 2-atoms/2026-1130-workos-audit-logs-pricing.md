---
id: 2026-1130-workos-audit-logs-pricing
type: atom
certainty: solid
sources: [sources/2026-11-30-workos-pricing.md]
links: ["[[2026-1130-workos-radar-pricing]]", "[[2026-1130-workos-1m-free-mau]]"]
---
## Claim

**WorkOS Audit Logs pricing** is $0 per month base with $125 / mo per SIEM connection and $99 / mo per million events stored, featuring event retention tiers that scale from 10M up to 50M+ events. Per-SIEM-connection pricing at $125 / mo aligns costs with the number of integrated SIEM tools. Event retention tiers provide cost control for compliance requirements, and teams can retain 50M+ events for $99/M depending on volume.

## Why It Matters

The $0 base cost and $99 per million events makes audit log storage affordable for most teams, while the per-SIEM-connection model at $125 / mo aligns costs with the number of integrated SIEM tools. Event retention tiers provide cost control for compliance requirements, and teams can retain 50M+ events for $99/M depending on volume. Teams needing both compliance logging and real-time bot protection will pay both Audit Logs and Radar rates.

## [FRICTION]

> [[2026-1130-workos-radar-pricing]] offers free first 1K checks and $100 / mo per 50K checks for bot/fraud protection, while this atom describes Audit Logs at $99 / mo per million events. Both are security-related WorkOS products with usage-based pricing, but they serve different purposes: Audit Logs is for compliance and exported events, while Radar is real-time protection. The friction: a team needing both compliance logging and real-time bot protection will pay both rates, and the different unit economics (per million events vs. per 50K checks) make direct cost comparison difficult without mapping event volumes to check volumes.