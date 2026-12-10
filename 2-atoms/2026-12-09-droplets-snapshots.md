--- 
id: 2026-12-09-droplets-snapshots 
type: atom 
certainty: solid 
sources: [sources/2026-12-09-droplets.md] 
links: ["[[2026-12-09-droplets-basic]]", "[[2026-12-09-droplets-storage-optimized"]] 
--- 

## Claim
DigitalOcean Droplet Snapshots cost $0.06/GB per month, providing point-in-time copies of Droplet storage that can be used for recovery, cloning, or migration to other Droplets or regions.

## Why It Matters
Snapshots at $0.06/GB per month offer a cost-effective way to preserve Droplet state for recovery from accidents, testing changes before production deployment, or migrating to different hardware or regions. The per-GB pricing means costs scale with Droplet size, and users can selectively snapshot only the data they need to protect. This is significantly cheaper than keeping reserved resources for failover and provides a simple backup mechanism without additional API complexity.

## Friction
[[2026-12-09-droplets-backups]] percentage-based backup plans (20% weekly, 30% daily) may be more cost-effective for small Droplets where 20-30% of the monthly cost is less than $0.06/GB per month, while large Storage-Optimized Droplets with high per-GB costs may make snapshots relatively cheaper. [[2026-12-09-droplets-per-second-billing]] users running frequent workloads may need snapshots more often, increasing monthly snapshot costs beyond the base compute budget. Users must balance the simplicity of snapshot-based recovery against the structured retention of backup plans.