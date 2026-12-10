---
id: 2026-12-06-clerk-addons-directory-sms
type: atom
certainty: solid
sources: [sources/2026-12-06-clerk-com-7d9e2e6a67.md]
links: ["[[2026-12-01-clerk-b2b-auth-addon]]", "[[2026-12-01-auth0-pricing]]"]
---

## Claim

Clerk's add-ons apply to all plans and include B2B Authentication (free in all plans, 100 MRO included per app, then $1/mo each with volume discounts), Protect (free in all plans, brute force prevention on by default, basic captcha/challenge device checks, advanced protections like rate limits and country restrictions on Business plan), Administration (free in all plans, 5 impersonations per month, enhanced add-on at $100/mo or $85/mo billed annually for unlimited impersonations), Billing (0.7% of billing volume, Stripe 2.9% + $0.30 + Clerk Billing 0.7%, all features included for subscription billing), Directory Sync (included 1 connection per app on paid plans, additional $75/mo each from January 1, 2027, with volume discounts), and SMS Authentication ($0.01 per SMS in US and Canada, market rate for international). B2B Authentication is the only add-on free in all plans including Hobby; Protect, Administration, and Billing are also free in all plans; Directory Sync starts free on paid plans then charges $75/mo per additional connection from Jan 2027; SMS fees apply per message.

## Why It Matters

Add-on costs accumulate across applications since they apply to all apps in the workspace. B2B Authentication's 100 included MROs per app make it generous for early-stage B2B products, while the enhanced add-on's unlimited members and custom roles provide scalability. Directory Sync pricing shifts on January 1, 2027, adding $75/mo per additional connection beyond the included one. SMS Authentication costs $0.01 per message in US/Canada, with market rates applying internationally, so apps with high SMS volume should factor this into their auth budget.

## [FRICTION]

> No friction detected with existing atoms. The B2B Authentication add-on being free across all tiers is confirmed consistent across the 2026-12-01 and 2026-12-06 captures, maintaining continuity. Directory Sync's $75/mo per-connection pricing from January 2027 is a forward-looking change not present in earlier captures, but it does not contradict the established free-in-all-plans invariant for B2B Authentication, Protect, or Administration. The SMS Authentication pricing at $0.01 per SMS is new information that extends — but does not conflict with — the existing add-on coverage.
