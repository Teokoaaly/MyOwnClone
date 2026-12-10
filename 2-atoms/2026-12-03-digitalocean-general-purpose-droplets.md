---
id: 2026-12-03-digitalocean-general-purpose-droplets
type: atom
certainty: solid
sources: [sources/2026-12-03-digitalocean-droplets-pricing.md]
links: ["[[2026-12-03-digitalocean-per-second-billing]]", "[[2026-12-03-digitalocean-cpu-optimized-droplets]]"]
---
## Claim
General Purpose Droplets have a balanced ratio of memory to dedicated CPU, suitable for a wide variety of production workloads. They're best for general purpose workloads that require dedicated computing power. The Premium variant also provides up to 10Gbps outbound network speeds and NVMe SSDs.

## Why It Matters
General Purpose Droplets offer the most versatile configuration among Droplet types, supporting a broad range of production workloads from web servers to development environments. The balanced memory-to-CPU ratio ensures adequate resources for most applications without over-provisioning.

## [FRICTION]
> [[2026-12-03-digitalocean-cpu-optimized-droplets]] provides higher per-core performance with dedicated 2.6GHz+ vCPUs at a lower memory-to-CPU ratio (2:1), while General Purpose Droplets balance memory and CPU at higher memory-to-CPU ratios. Workloads that are memory-intensive but CPU-light may prefer General Purpose, while latency-sensitive compute-bound workloads may require CPU-Optimized. The choice depends on the specific workload profile.