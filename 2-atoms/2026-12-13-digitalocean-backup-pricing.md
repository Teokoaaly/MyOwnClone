---
id: 2026-12-13-digitalocean-backup-pricing
type: atom
certainty: solid
sources: [sources/2026-12-13-digitalocean-pricing-droplets.md]
links: ["[[2026-12-13-digitalocean-basic-droplets]]", "\"[[2026-12-13-digitalocean-per-second-billing]]\""]
---

## Claim

DigitalOcean Backup plans offer percentage-based backups (20% weekly or 30% daily of Droplet cost) or usage-based plans starting at $0.01/GiB per month with highly flexible frequencies (up to every 4 hours) and custom retention periods ranging from 3 days to 6 months.

## Why It Matters

Backup pricing provides flexible options for data protection, allowing customers to choose between percentage-based schemes tied to Droplet cost or usage-based plans that charge only for the storage consumed, with the ability to set custom retention windows matching compliance or operational requirements.

## [FRICTION]

> [[2026-12-13-digitalocean-per-second-billing]] bills compute resources per-second while Backup plans charge per GiB per month for storage. The per-second model optimizes cost for compute-intensive, short-lived workloads, while the backup pricing model optimizes cost for long-term data retention needs. Customers running short-lived workloads with per-second billing may still need backup storage priced per GiB-month, creating a mixed pricing structure across the infrastructure stack that requires separate cost optimization decisions for compute versus storage.