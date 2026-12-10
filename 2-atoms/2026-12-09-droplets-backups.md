--- 
id: 2026-12-09-droplets-backups 
type: atom 
certainty: solid 
sources: [sources/2026-12-09-droplets.md] 
links: ["[[2026-12-09-droplets-basic]]", "[[2026-12-09-droplets-per-second-billing"]] 
--- 

## Claim
DigitalOcean offers Backup plans for Droplets with two options: percentage-based backups set at 20% (weekly) or 30% (daily) of Droplet cost, and usage-based plans starting at $0.01/GiB per month that offer highly flexible frequencies (up to every 4 hours) and custom retention periods (3 days to 6 months).

## Why It Matters
Backup plans provide a mechanism for data protection and disaster recovery without requiring users to manage snapshots manually. The percentage-based option is simple and integrated directly into the Droplet workflow, while the usage-based option offers greater flexibility for users with specific retention and frequency requirements. Understanding the cost implications of each option helps users budget for data protection alongside their compute costs.

## Friction
[[2026-12-09-droplets-per-second-billing]] per-second billing users may underestimate backup costs as a percentage of already-granular compute costs, especially on percentage-based plans where the backup percentage applies to the monthly rate. [[2026-12-09-droplets-storage-optimized]] Storage-Optimized Droplet users already paying a premium for NVMe SSDs may find additional backup costs disproportionate, requiring careful cost-benefit analysis between built-in backup plans and external snapshot strategies using the $0.06/GB per month snapshot pricing.