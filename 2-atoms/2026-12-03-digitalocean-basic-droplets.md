---
id: 2026-12-03-digitalocean-basic-droplets
type: atom
certainty: solid
sources: [sources/2026-12-03-digitalocean-droplets-pricing.md]
links: ["[[2026-12-03-digitalocean-per-second-billing]]", "[[2026-12-03-digitalocean-cpu-optimized-droplets]]"]
---
## Claim
Basic Droplets have the most efficient CPU usage at a lower cost for workloads that underuse dedicated threads, ideal for bursty applications that can handle variable levels of CPU. Available in Regular, Premium Intel, and Premium AMD CPU options.

## Why It Matters
Basic Droplets provide the lowest cost entry point into DigitalOcean's infrastructure, with memory configurations from 512 MiB to 16 GiB and transfer allowances from 500 GiB to 6 TiB. They are priced lowest per hour and per month among the standard droplet types, making them suitable for development, testing, and low-traffic applications.

## [FRICTION]
> [[2026-12-03-digitalocean-cpu-optimized-droplets]] provides a 2:1 memory-to-CPU ratio with faster dedicated vCPUs (2.6GHz+) and NVMe SSDs (Premium), while Basic Droplets use older generation hardware with less aggressive CPU optimizations. Workloads requiring consistent high-performance CPU may be constrained to CPU-Optimized or v5 types, forcing a trade-off between cost (Basic) and hardware capability (CPU-Optimized/v5).