# WorkOS Pricing — 2026-11-11 Capture Briefing

*Last updated: 2026-11-11*

## Overview

Captured WorkOS pricing page (https://workos.com/pricing) on 2026-11-11. The page outlines 4 pricing tiers (Pay as you go, Annual Credits) plus add-ons (AuthKit, SSO, Directory Sync, Audit Logs, Radar, Custom Domain). Total word count: 1067. Status: ready.

## Key Ideas

- **Pay as you go model**: Scales with growth, automatic volume discounts, first 1M active users free, dedicated Slack channel, transparent pricing with no hidden fees. Entry point for teams starting fast and paying only for what they need.

- **Annual credits model**: Pre-pay for credit discounts on top of pay as you go features, 99.99% uptime SLA, guided migration and onboarding, guaranteed support SLA. Designed for growth-focused teams needing predictability.

- **1M free MAU threshold**: WorkOS User Management is free for up to 1 million monthly active users, defined as users performing any action (sign up, sign in, profile update) within the calendar month. Directly reduces early-stage costs.

- **AuthKit pricing**: $0 / mo for up to 1M MAU, then $2,500 / mo per additional 1M users. Volume pricing scales cost per user as MAU increases, making enterprise-grade auth accessible at scale.

- **SSO pricing**: $125 / connection / mo for 1-15 connections, with volume discounts: 20% off (down to $100) for 16-30, 36% off (down to $80) for 31-50, 48% off (down to $65) for 51-100. Per-connection billing regardless of end-user count.

- **Directory Sync pricing**: Identical structure to SSO — $125 / connection / mo for 1-15, same volume discount tiers. Same connection counting rules apply.

- **Audit Logs pricing**: $0 / mo base, $99 / mo per million events stored. Per-SIEM-connection pricing at $125 / mo. Event retention tiers from 10M to 50M+ events.

- **Radar pricing**: Free first 1,000 checks / mo, then $100 / mo per 50K checks. Real-time protection against bots, fraud, and abuse. Volume pricing scales with detection volume.

- **Custom Domain add-on**: $99 / mo for custom domain on AuthKit, Admin Portal, and email sender address. Available for all accounts regardless of plan tier.

- **Connection counting**: One connection = one enterprise customer supported with SSO or Directory Sync. Billed the same regardless of identity provider, directory service, or total number of end users. End-user count does not affect pricing.

- **Volume discounts**: 20% off at 16-30 connections, 36% off at 31-50, 48% off at 51-100. Identical structure for both SSO and Directory Sync. Significant savings for mid-to-large enterprises.

- **Enterprise differentiators**: Dedicated support account manager, quarterly architecture review, 24×7×365 response SLAs (Enterprise plan). Staging environment free for testing vs production with real data.

- **Admin Portal**: Fully functional without customization, included in all accounts. Custom branding and custom domains available for additional monthly fee.

## Frictions & Contradictions

- **Pay as you go vs Annual credits**: Pay as you go is the default model with automatic volume discounts and 1M free MAU; annual credits are an upgrade path with pre-pay discounts and premium SLAs. Both can be true: pay as you go is the entry model, annual credits are a commitment path. The friction is that access to different pricing tiers does not require upgrading, but the feature sets and SLAs differ significantly.

- **SSO vs Directory Sync pricing**: Both have identical per-connection price tiers (20/36/48% discounts), but a customer needing both products for the same connections pays double — $65/ea × 2 = $130/ea total for 51-100 connections. The friction: connection counting may be separate in each product, potentially double-counting costs.

- **Audit Logs vs Radar pricing**: Audit Logs at $99 / mo per million events stored; Radar at $100 / mo per 50K checks. Different units (events vs. checks) make direct cost comparison difficult without mapping event volumes to check volumes. Both are security-related but serve different purposes (compliance logging vs. real-time protection).

- **1M free MAU vs per-connection billing**: The 1M free MAU applies to User Management specifically, while SSO and Directory Sync bill per connection regardless of MAU. A team with one enterprise customer having 1M+ MAU could owe for User Management once they exceed the free tier, while SSO/Directory Sync costs remain unchanged — two different pricing dimensions that can overlap but are not the same.

- **Custom domain on annual credits**: The $99 / mo custom domain add-on is a separate line item not bundled into credit pre-pay pricing. A team on annual credits still pays $99 / mo extra for a custom domain, which may or may not be discountable depending on the volume of pre-paid credits.

## Open Questions

- How does the 1M MAU free tier interact with connection-based pricing for teams with very large enterprise customers?
- Are annual credit discounts applicable to the custom domain add-on?
- What is the exact conversion between Radar checks and Audit Log events for teams using both products?
- Does the Admin Portal's "functional without customization" claim include custom domain support out of the box?
- How are volume discounts applied when a customer has both SSO and Directory Sync — applied per product or aggregated across both?

## Atoms Created

10 atomic notes created in `2-atoms/`:
- 2026-1111-workos-pay-as-you-go.md
- 2026-1111-workos-annual-credits.md
- 2026-1111-workos-1m-free-mau.md
- 2026-1111-workos-authkit-pricing.md
- 2026-1111-workos-sso-pricing.md
- 2026-1111-workos-directory-sync-pricing.md
- 2026-1111-workos-audit-logs-pricing.md
- 2026-1111-workos-radar-pricing.md
- 2026-1111-workos-connection-counting.md
- 2026-1111-workos-custom-domain.md
- 2026-1111-workos-volume-discounts.md