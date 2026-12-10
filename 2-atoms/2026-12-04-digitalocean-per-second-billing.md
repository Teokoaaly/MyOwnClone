---
id: 2026-12-04-digitalocean-per-second-billing
type: atom
certainty: solid
sources: [sources/2026-12-04-digitalocean-droplets-pricing.md]
links: ["[[2026-12-04-digitalocean-basic-droplets]]", "[[2026-12-04-digitalocean-v5-droplets]]"]
---
## Claim
Effective January 1, 2026, DigitalOcean moved to per-second billing for Droplets with a minimum charge of 60 seconds or $0.01, whichever is higher, offering truly granular cost control for short-lived workloads.

## Why It Matters
Per-second billing drastically reduces spending on short-lived workloads like batch jobs and automated testing, which previously incurred minimum hourly charges. This model offers truly granular cost control compared to the previous monthly-capped bundled plans, enabling more precise budget management for intermittent workloads.

## [FRICTION]
> [[2026-12-04-digitalocean-basic-droplets]] uses monthly-capped bundled pricing with hourly minimums, while per-second billing charges per actual second used with a 60-second minimum. Workloads with highly variable or very short runtimes benefit from per-second billing, while consistently long-running workloads may be more cost-effective under the monthly-capped Basic Droplet model. The two billing models serve different use cases without a unified framework, requiring customers to choose based on their specific workload patterns.