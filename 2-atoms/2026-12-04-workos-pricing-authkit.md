---
id: 2026-12-04-workos-pricing-authkit
type: atom
certainty: solid
sources: [sources/2026-12-04-workos-pricing.md]
links: ["[[2026-12-04-workos-pricing]]", "[[myownclone]]"]
---
## Claim
WorkOS AuthKit pricing: **up to 1 million active users free**, **$2,500 / mo per additional 1M users**. The first 1M users incur no charge; beyond that, $2,500 monthly per million active users (MAU).

## Why It Matters
AuthKit's free tier up to 1M MAU makes user management cost-effective for growing startups. The $2,500 / mo incremental block only applies at multi-million user scale, which is prohibitive for most SaaS products. For MyOwnClone, this means AuthKit effectively costs $0 at beta scale and remains negligible until serious enterprise adoption — the real cost drivers are SSO connections and Directory Sync, not user seats.

## [FRICTION]
> The Oct 2026 atom [[2026-1031-workos-authkit-primer-millon-de-mau-gratis]] claims WorkOS pricing is "per-API-call or per-product with tiered plans, creating a hybrid cost model where cost depends on API usage volume and selected products rather than per-user seats." This atom presses that claim because the pricing page **publishes no per-API-call billing unit**: published units are MAU (AuthKit), connections (SSO/Directory SIEM), events retained (Audit Logs), and checks (Radar). Both models cannot be fully correct: either there is a per-call table not captured in the dump, or the real model is "per measured product" rather than "per API call." marked for human judgment, not auto-resolved.