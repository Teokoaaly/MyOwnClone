---
url: https://www.aiven.io/pricing
captured: 2026-12-04
word_count: 11115
status: raw
---
# Plans & Pricing

Aiven's pricing is all-inclusive and transparent, providing you with the confidence and ease to forecast monthly expenses without any surprises from variable costs.

## PostgreSQL®

| Plan | Price/month | CPU | RAM | Storage | Clouds |
|---|---|---|---|---|---|
| Free | $0 | 1 dedicated VM | 1 GB RAM | 1 GB total storage | Limited |
| Developer | $5 | 1 dedicated VM | 1 GB RAM | 8 GB total storage | Limited |
| Hobbyist | $12+ | 1 dedicated VM | 1 GB RAM | 8 GB total storage | DigitalOcean, Google Cloud |
| Startup | $75+ | 1 VM | 2-32 CPU | 4-192 GB RAM | 80 GB-11 TB | AWS, DigitalOcean, Google Cloud, Microsoft Azure, OVH, UpCloud |
| Business | $180+ | 2 VMs | 2-32 CPU | 4-192 GB RAM | 80 GB-11 TB | All clouds |
| Premium | $270+ | 3 VMs | 2-32 CPU | 4-192 GB RAM | 80 GB-11 TB | All clouds |

### Features by plan

| Feature | Free | Developer | Hobbyist | Startup | Business | Premium |
|---|---|---|---|---|---|---|
| Dedicated VMs | 1 | 1 | 1 | 1 | 2 | 3 |
| CPU per VM | 1 | 1 | 1 | 2-32 | 2-32 | 2-32 |
| RAM per VM | 1 GB | 1 GB | 1 GB | 4-192 GB | 4-192 GB | 4-192 GB |
| Total storage | 1 GB | 8 GB | 8 GB | 80 GB-11 TB | 80 GB-11 TB | 80 GB-11 TB |
| Clouds | Limited | Limited | DigitalOcean, Google Cloud | AWS, DigitalOcean, Google Cloud, Microsoft Azure, OVH, UpCloud | All clouds | All clouds |
| High availability | - | - | - | 99.99% SLA | 99.99% SLA | 99.99% SLA |
| Read-only replica | - | - | - | - | - | - |
| Point-in-time restore | Single backup only | Single backup only | Single backup only | 2 days | 14 days | 30 days |
| Connection pooling | - | - | - | - | - | - |
| Extensions (PostGIS, PL/v8, etc) | - | - | - | - | - | - |
| Performance graphs | - | - | - | - | - | - |
| Data encrypted on disk and network | - | - | - | - | - | - |
| Real-time backups to remote location | - | - | - | - | - | - |
| VPC peering | - | - | - | - | AWS, GCP, Microsoft Azure | AWS, GCP, Microsoft Azure |
| Multiple logical databases | - | - | - | - | - | - |
| Database forks | - | - | - | - | - | - |
| Support | Documentation | Documentation | Email best-effort | Email best-effort | Email best-effort | Email best-effort |

## B2 Cloud Storage

Always-hot cloud storage, predictably priced. Starts at $6.95/ TB / mo. Free 3x monthly egress. No minimum file size or storage duration fees.

## Backblaze B2 Overdrive

Designed for performance-critical workloads in AI/ML, HPC, research & life sciences. Starts at $15/ TB / mo. Multi-petabyte commitment required. Unlimited free egress.

## Pricing philosophy

You pay an hourly rate per service. That rate covers the managed data service itself, the underlying cloud infrastructure, and everything Aiven does to keep it running: provisioning, monitoring, local backups, version upgrades, security patching, and 24/7 reliability operations.

There are no separate line items for high availability, or routine maintenance. Your bill changes only when you change something: choose a larger plan, add extra storage, spin up additional services, upgrade your support tier, or enable BYOC. Services are billed by the hour and invoiced monthly.

Aiven bundles the software, infrastructure, and the operational expertise into a single, predictable hourly rate. High availability, security hardening, and version upgrades are standard — not add-ons.

Your engineers focus on building products and data pipelines, not on running infrastructure or maintaining open source software.

## Compare with hyperscalers

While a hyperscaler's raw compute might appear cheaper on a list price, they typically meter networking, backups, data writes and reads, and high availability separately, which can lead to unpredictable monthly expenses and "bill shock."

When you add those costs up, plus the ongoing cost of your team managing it, the gap closes quickly, and often inverts.

Aiven bundles the software, infrastructure, and the operational expertise into a single, predictable hourly rate. High availability, security hardening, and version upgrades are standard — not add-ons.

## Available marketplaces

- AWS marketplace
- Google marketplace
- Microsoft marketplace
- Oracle marketplace

## FAQs

### How does Aiven pricing work?

You pay an hourly rate per service. That rate covers the managed data service itself, the underlying cloud infrastructure, and everything Aiven does to keep it running: provisioning, monitoring, local backups, version upgrades, security patching, and 24/7 reliability operations. There are no separate line items for high availability, or routine maintenance. Your bill changes only when you change something.

### Why does Aiven have different pricing plans?

Aiven pricing is designed to make production data infrastructure performant and predictable. Different plans cater to different stages of adoption and maturity: learning, development, production (startup), production (business), and production (premium).

### How does Aiven pricing compare to similar services offered by hyperscalers?

Many organizations focus only on the infrastructure bill and miss the costs associated with engineering labor, manual maintenance, and incident response. When you add those costs up, plus the ongoing cost of your team managing it, the gap closes quickly, and often inverts. Aiven bundles the software, infrastructure, and the operational expertise into a single, predictable hourly rate.

### How does Aiven pricing compare to service-specific vendors?

Service-specific vendors often tier their pricing by feature access. Aiven gives you Kafka, PostgreSQL, OpenSearch, ClickHouse, Valkey, and more under one platform, one contract, and one invoice. Most service-specific vendors are tied to one or two clouds. Aiven runs on AWS, Google Cloud, Azure, and others, in 100+ regions — with the same operational experience everywhere.

### What does support cost, and is it included?

A baseline support tier is included with every Aiven plan at no extra charge. For teams with stricter response time requirements or production SLA needs, Aiven offers upgraded support tiers that provide faster response times, dedicated support contacts, and stronger SLA guarantees. These are priced as an add-on to your service plan.

### How is Aiven Runtime billed?

Aiven Runtime bills like every other Aiven service: an hourly rate for your plan, starting when your app is created and running until you power it off or delete it. There's no separate charge for build time or idle periods.

### What future price changes are planned?

Billing will move to usage-based, including active app runtime, plus applicable storage and network egress costs.

### Can I change my application plan later?

Yes. You can scale your application by changing the application plan directly in the Aiven Console.