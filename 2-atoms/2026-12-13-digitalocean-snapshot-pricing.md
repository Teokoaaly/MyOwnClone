---
id: 2026-12-13-digitalocean-snapshot-pricing
type: atom
certainty: solid
sources: [sources/2026-12-13-digitalocean-pricing-droplets.md]
links: ["[[2026-12-13-digitalocean-basic-droplets]]", "\"[[2026-12-13-digitalocean-per-second-billing]]\""]
---

## Claim

DigitalOcean Droplet Snapshots cost $0.06 per GB per month, providing point-in-time copies of Droplet storage that can be used for recovery, testing, or creating new Droplets.

## Why It Matters

Snapshot pricing at $0.06/GB per month offers an affordable way to preserve Droplet states for disaster recovery, compliance, or to clone environments, though costs scale with storage size and persistent snapshots add ongoing monthly expense to the infrastructure budget.

## [FRICTION]

> [[2026-12-13-digitalocean-per-second-billing]] bills compute resources per-second while Snapshot pricing charges per GB per month for stored point-in-time copies. The per-second model optimizes cost for active, running workloads, while snapshot pricing is a fixed monthly cost for stored data. Customers running per-second billed Droplets incur both compute costs (per-second) and snapshot storage costs (per GB per month), requiring separate optimization for active vs. archived data, as the two pricing models serve complementary but distinct purposes in the data lifecycle.