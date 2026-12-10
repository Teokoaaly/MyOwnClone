---
id: 2026-12-06-clerk-pricing-plans
type: atom
certainty: solid
sources: [sources/2026-12-06-clerk-com-7d9e2e6a67.md]
links: ["[[2026-11-11-clerk-retention-periods]]", "[[2026-12-01-auth0-pricing]]"]
---

## Claim

Clerk offers four pricing tiers: Hobby (free, no credit card required), Pro ($20/mo billed annually or $25/mo monthly), Business ($250/mo billed annually or $300/mo monthly), and Enterprise (custom annual pricing). Every plan supports unlimited applications. Hobby includes up to 3 dashboard seats, 50,000 MRU limit per app, up to 5 user impersonations, and basic APIs/prebuilt UIs. Pro adds MFA, satellite domains, custom session lifetime, application logs with 7-day retention, and SMS authentication. Business adds 10 dashboard seats, SOC2 report, enhanced dashboard roles, enterprise SSO for workspace, priority support, and application/admin logs with 30-day retention. Enterprise adds annual committed use discounts, 99.99% uptime SLA, premium support options, dedicated technical account manager, dedicated Slack channel, custom retention, log sink destinations, HIPAA compliance with BAA, white-glove onboarding & migration support, and custom security questionnaires.

## Why It Matters

The tiered model lets teams start free and scale predictably: Hobby validates ideas, Pro adds production features, Business enables compliance and team management, and Enterprise delivers SLAs and white-glove support. Pricing is per-month billed annually for Pro/Business, with volume-dependent MRU overage rates applying above 50,000 Monthly Retained Users per app.

## [FRICTION]

> [[2026-11-11-clerk-retention-periods]] defines retention windows per plan (Hobby: 1 day, Pro: 7 days, Business/Enterprise: 30 days) and states that a user counts as retained only if they return 24+ hours after signing up. This atom's MRU overage tiers operate on the same 24-hour counting threshold, so both descriptions are consistent — the friction is only apparent if one assumes MRU billing uses a different retention definition than the one governing which users count toward the 50K included limit.
