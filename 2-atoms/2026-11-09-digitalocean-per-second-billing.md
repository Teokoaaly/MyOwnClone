--- 
id: 2026-11-09-digitalocean-per-second-billing
type: atom
certainty: solid
sources: [sources/2026-11-09-www-digitalocean-com-pricing-droplets.md]
links: ["[[2026-1031-digitalocean-droplets-pricing]]", "[[20261107-digitalocean-per-second-billing]]"]
---
## Claim
Effective January 1, 2026, DigitalOcean moved to per-second billing for Droplets (with a minimum charge of 60 seconds or $0.01, whichever is higher). This offers truly granular cost control, drastically reducing spending on short-lived workloads like running batch jobs and automated testing.

## Why It Matters
Per-second billing fundamentally changes the cost calculus for ephemeral workloads. Previously, Droplets were billed hourly with a minimum hour charge, meaning short-lived tasks incurred the full hour cost regardless of actual runtime. The 60-second minimum means a workload running 1 minute costs the same as one running 59 seconds, but anything beyond that prorates precisely. This makes Droplets much more competitive against serverless or container-based pricing models for workloads with intermittent execution patterns.

## Friction
The 60-second minimum charge means workloads under 60 seconds get no benefit from per-second granularity — they pay the full $0.01 minimum regardless of actual duration. This atom was created from the 2026-11-09 capture confirming the policy is still in effect; the policy effective date of January 1, 2026 means any Droplet created before that date may still follow hourly billing. Verification needed: confirm whether existing Droplets grandfathered into hourly billing or automatically migrated.