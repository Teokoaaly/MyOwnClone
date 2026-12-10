--- 
id: 2026-11-30-digitalocean-storage-optimized-droplets
type: atom
certainty: solid
sources: [sources/2026-11-30-digitalocean-droplets-pricing.md]
links: ["[[2026-11-30-digitalocean-per-second-billing]]", "[[2026-11-30-digitalocean-memory-optimized-droplets]]"]
--- 
## Claim
Storage-Optimized Droplets use NVMe (non-volatile memory express), which is an interface protocol explicitly built for modern SSDs. It takes advantage of parallelism to deliver disk performance that can be order of magnitude faster than our regular SSDs.

## Why It Matters
Storage-Optimized Droplets are designed for I/O-intensive workloads that require maximum disk throughput, such as high-performance databases, distributed file systems, and compute workloads with large sequential I/O patterns. The NVMe interface delivers latency and throughput an order of magnitude better than traditional SSDs, making these Droplets suitable for workloads where storage performance is the primary bottleneck.

## Friction
The extreme I/O focus comes at the cost of memory capacity — these Droplets have the lowest memory-to-CPU ratio of any Droplet type, limiting their suitability for memory-intensive workloads. The premium pricing for NVMe performance may be wasteful for workloads with modest I/O requirements where regular SSDs suffice. This atom does not address the workload patterns that favor sequential vs. random I/O, which significantly affect real-world performance per dollar.