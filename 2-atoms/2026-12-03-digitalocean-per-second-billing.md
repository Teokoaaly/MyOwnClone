---
id: 2026-12-03-digitalocean-per-second-billing
type: atom
certainty: solid
sources: [sources/2026-12-03-digitalocean-droplets-pricing.md]
links: ["[[2026-12-03-digitalocean-basic-droplets]]", "[[2026-12-03-digitalocean-cpu-optimized-droplets]]"]
---
## Claim
Effective January 1, 2026, Droplets moved to per-second billing (with a minimum charge of 60 seconds or $0.01, whichever is higher), offering truly granular cost control for short-lived workloads.

## Why It Matters
This represents a fundamental shift from pure monthly pricing to per-second granular billing, drastically reducing spending on ephemeral workloads like batch jobs and automated testing. Customers only pay for actual usage time, with the 60-second minimum ensuring billing efficiency.

## [FRICTION]
> [[2026-12-03-digitalocean-basic-droplets]] lists hourly and monthly rates for Basic Droplets, while per-second billing exposes the true per-second cost structure. For short-lived workloads, per-second billing will almost always be cheaper than hourly caps; for long-running workloads, monthly caps may still offer savings. The friction lies in comparing costs across mixed workloads where some benefit from per-second granularity and others from monthly predictability.