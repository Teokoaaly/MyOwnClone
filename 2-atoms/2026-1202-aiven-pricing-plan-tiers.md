---
id: 2026-1202-aiven-pricing-plan-tiers
type: atom
certainty: solid
sources: [sources/2026-12-02-aiven-pricing.md]
links: []
---

## Claim

Aiven offers 6 PostgreSQL pricing tiers from Free at $0/month to Premium at $270/month. Free and Developer plans are limited to 1 VM with 1 CPU and 1GB RAM, cannot select cloud or region, and include only documentation support. Hobbyist adds 8GB storage at $12/month. Startup ($75/month) introduces the 99.99% SLA, 80GB-11TB storage, and 6 cloud provider options. Business ($180/month) adds high availability with 2 dedicated VMs. Premium ($270/month) adds a standby node for a third dedicated VM and hourly pricing starting at $0.37/hour.

## Why It Matters

The tier jump from Hobbyist to Startup ($75/month = ~$2.50/day) is the entry point for production use, bringing SLA guarantees, larger storage, and multi-cloud flexibility. For MyOwnClone, this confirms that any paid tenant requiring SLA compliance must select Startup or higher, aligning with the minimum fixed compliance cost model in [[2026-1022-costes-por-categoria-tenant]]. The hourly rate gradient from $0 to $0.37/hour represents a 150x cost increase reflecting the progression from dev/experimentation to enterprise workloads.

## 2026-12-02 — initial capture

Source: `sources/2026-12-02-aiven-pricing.md`. Six plans: Free ($0), Developer ($5), Hobbyist ($12+), Startup ($75+), Business ($180+), Premium ($270+). Free/Developer cannot select cloud or region. Dynamic disk sizing available from Startup upward. PITR retention: Free/Developer/Hobbyist = single backup only, Startup = 2 days, Business = 14 days, Premium = 30 days. High availability: absent below Startup, 99.99% at Startup, high availability at Business, standby at Premium.
