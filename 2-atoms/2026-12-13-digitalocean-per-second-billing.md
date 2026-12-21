---
id: 2026-12-13-digitalocean-per-second-billing
type: atom
certainty: solid
sources: [sources/2026-12-13-digitalocean-pricing-droplets.md]
links: ["[[2026-12-13-digitalocean-basic-droplets]]", "\"[[2026-12-13-digitalocean-v5-droplets]]\""]
---

## Claim

DigitalOcean Droplets are billed on a per-second basis with a 60-second minimum charge (or $0.01, whichever is higher) since January 1, 2026, offering truly granular cost control for short-lived workloads.

## Why It Matters

Per-second billing with a 60-second minimum drastically reduces spending on short-lived workloads like running batch jobs and automated testing, offering cost optimization for bursty, variable workloads that previously would have incurred a full hour charge under the old monthly-capped bundled pricing model.

## [FRICTION]

> [[2026-12-13-digitalocean-basic-droplets]] uses monthly-capped bundled plans where customers pay a flat monthly rate regardless of actual hours used, while per-second billing charges only for the seconds consumed with a 60-second minimum. Workloads with highly variable or very short runtimes benefit from per-second billing, while consistently long-running workloads may be more cost-effective under the monthly-capped Basic Droplet model. Customers must choose between cost optimization for their specific workload pattern and the simplicity of a single pricing model, as both approaches cannot be simultaneously optimal for all usage patterns.