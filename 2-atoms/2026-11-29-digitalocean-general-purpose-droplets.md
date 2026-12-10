---
id: 2026-11-29-digitalocean-general-purpose-droplets
type: atom
certainty: solid
sources: [sources/2026-11-29-digitalocean-droplets-pricing.md]
links: ["[[2026-11-29-digitalocean-v5-droplets]]", "[[2026-11-29-digitalocean-cpu-optimized-droplets]]"]
---
## Claim
General Purpose Droplets offer a balanced ratio of memory to dedicated CPU, suitable for a wide variety of production workloads.

## Why It Matters
General Purpose Droplets provide the most versatile option across the lineup, with memory configurations from 8 GiB to 128 GiB and vCPU counts from 2 to 40. They bridge the gap between the lower-cost Basic Droplets and the high-performance CPU-Optimized Droplets, making them the default choice for most production applications, databases, and web servers.

## [FRICTION]
> [[2026-11-29-digitalocean-cpu-optimized-droplets]] charges a premium for dedicated high-GHz vCPUs and NVMe, while General Purpose Droplets use more modest CPU frequencies and SSD storage. Workloads that are CPU-bound with high single-thread demands may experience slower execution than on CPU-Optimized Droplets, yet pay significantly less. The trade-off is between raw single-thread performance and overall cost efficiency for mixed workloads.