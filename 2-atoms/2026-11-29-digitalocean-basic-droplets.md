---
id: 2026-11-29-digitalocean-basic-droplets
type: atom
certainty: solid
sources: [sources/2026-11-29-digitalocean-droplets-pricing.md]
links: ["[[2026-11-29-digitalocean-v5-droplets]]", "[[2026-11-29-digitalocean-general-purpose-droplets]]"]
---
## Claim
Basic Droplets offer the most efficient CPU usage at lower cost for workloads that underuse dedicated threads, ideal for bursty applications.

## Why It Matters
Basic Droplets provide the lowest cost entry point into DigitalOcean's infrastructure, with memory configurations from 512 MiB to 16 GiB and transfer allowances from 500 GiB to 6 TiB. They are priced lowest per hour and per month among the standard droplet types, making them suitable for development, testing, and low-traffic applications.

## [FRICTION]
> [[2026-11-29-digitalocean-v5-droplets]] introduces 5th Gen AMD EPYC-based compute with different pricing (per-hour, no cap), while Basic Droplets use older generation hardware with monthly-capped bundled plans. Workloads requiring the latest CPU generation or specific AVX-512 features may be constrained to v5 or other optimized types, forcing a trade-off between cost (Basic) and hardware capability (v5).