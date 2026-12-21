--- 
id: 2026-12-20-digitalocean-per-second-billing
type: atom
certainty: solid
sources: [sources/2026-12-20-droplet-pricing-digitalocean-1.md]
links: ["[[2026-12-20-digitalocean-basic-droplets]]", "[[2026-12-20-digitalocean-cpu-optimized-droplets]]"]
--- 

## Claim
Effective January 2026, DigitalOcean moved to per-second billing for Droplets (with a minimum charge of 60 seconds). This offers truly granular cost control, drastically reducing spending on short-lived workloads like running batch jobs and automated testing.

## Why It Matters
Per-second billing fundamentally changes the cost calculus for ephemeral workloads. Previously, Droplets were billed hourly with a minimum hour charge, meaning short-lived tasks incurred the full hour cost regardless of actual runtime. The 60-second minimum means a workload running 1 minute costs the same as one running 59 seconds, but anything beyond that prorates precisely. This makes Droplets much more competitive against serverless or container-based pricing models for workloads with intermittent execution patterns.

## Friction
The 60-second minimum charge means workloads under 60 seconds get no benefit from per-second granularity — they pay the full minimum regardless of actual duration. This atom was created from the 2026-12-20 capture confirming the policy is still in effect; the policy effective date of January 2026 means any Droplet created before that date may still follow hourly billing. Verification needed: confirm whether existing Droplets grandfathered into hourly billing or automatically migrated.