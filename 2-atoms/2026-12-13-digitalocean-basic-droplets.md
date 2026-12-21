---
id: 2026-12-13-digitalocean-basic-droplets
type: atom
certainty: solid
sources: [sources/2026-12-13-digitalocean-pricing-droplets.md]
links: ["[[2026-12-13-digitalocean-per-second-billing]]", "\"[[2026-12-13-digitalocean-v5-droplets]]\""]
---

## Claim

Basic Droplets offer the most cost-effective entry point into DigitalOcean's infrastructure with memory configurations from 512 MiB to 16 GiB and transfer allowances from 500 GiB to 6 TiB, priced lowest per hour and per month among standard droplet types.

## Why It Matters

Basic Droplets provide the lowest cost entry point into DigitalOcean's infrastructure, making them suitable for development, testing, and low-traffic applications. The monthly-capped pricing model protects against surprise costs for steady workloads, though per-second billing may be more economical for bursty, variable workloads.

## [FRICTION]

> [[2026-12-13-digitalocean-per-second-billing]] bills per-second with a 60-second minimum, while Basic Droplets use monthly-capped bundled plans. Workloads with highly variable or very short runtimes benefit from per-second billing, while consistently long-running workloads may be more cost-effective under the monthly-capped Basic Droplet model. Customers must choose between cost optimization for their specific workload pattern and the simplicity of a single pricing model.