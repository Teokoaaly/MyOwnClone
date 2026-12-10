---
id: 2026-12-08-clerk-pricing-tiers
type: atom
certainty: solid
sources: [sources/2026-12-08-clerk-pricing.md]
links: ["[[2026-12-06-clerk-pricing-plans]]", "[[2026-12-06-clerk-mru-billing]]"]
---

## Claim

Clerk's pricing has four tiers — Hobby (free), Pro ($20/mo annual / $25/mo monthly), Business ($250/mo annual / $300/mo monthly), and Enterprise (custom annual) — with explicit feature gating: Hobby includes basic auth features with up to 3 dashboard seats and 50,000 MRU limit; Pro adds MFA, satellite domains, custom session lifetime, SMS authentication, application logs with 7-day retention, and API keys/M2M tokens; Business adds 10 dashboard seats, SOC2 report, enhanced dashboard roles, enterprise SSO, priority support, application and admin logs with 30-day retention, Protect advanced protections, and volume-based MRU overage rates; Enterprise adds annual committed use discounts, 99.99% Uptime SLA, premium support options, dedicated technical account manager, dedicated Slack channel, custom retention, log sink destinations, HIPAA compliance with BAA, white-glove onboarding & migration support, and custom security questionnaires.

## Why It Matters

Teams can start with Hobby at zero cost and scale predictably: Hobby validates ideas, Pro adds production features, Business enables compliance and team management, and Enterprise delivers SLAs and white-glove support. The tier boundaries are clear — Pro's $20/mo entry point is dramatically lower than Auth0's $35/$150, and Business's per-seat and per-check costs ($20/additional seat, $0.002 per Protect check above 10K) create a variable-cost model that scales with usage rather than headcount alone. The January 1, 2027 price increase for additional SSO connections ($75/conn) and directory sync is a forward-looking cost signal teams should budget for.

## [FRICTION]

> [[2026-12-06-clerk-pricing-plans]] describes the same four tiers with nearly identical pricing ($20/$25 monthly for Pro, $250/$300 for Business), but this atom's claim about the $0 Hobby entry point and the January 2027 add-on price changes is not contradicted — it amplifies and adds the Enterprise tier and the specific add-on pricing timeline not covered in the prior atom. Both describe the tier structure consistently; the friction is only in the scope of features and add-on costs documented here versus there.

> [[2026-1101-clerk-precios-base-hobby-pro-business]] claims Clerk includes all authentication and user management features across every tier without feature gating. This atom explicitly documents feature gating per tier (Hobby has limited features, Pro adds more, Business adds more, Enterprise is custom), creating a direct contradiction. Clerk does include many features across tiers, but the "Full price breakdown" table in the source shows explicit feature differences (social connections, usernames, SMS, MFA, advanced protections) that are plan-gated, meaning both atoms cannot be fully correct in their absolute claims.
