--- 
id: 2026-11-30-digitalocean-basic-droplets
type: atom
certainty: solid
sources: [sources/2026-11-30-digitalocean-droplets-pricing.md]
links: ["[[2026-11-30-digitalocean-per-second-billing]]", "[[2026-11-30-digitalocean-cpu-optimized-droplets]]"]
--- 
## Claim
Basic Droplets have the most efficient CPU usage at a lower cost for workloads that underuse dedicated threads. They're ideal for bursty applications that can handle variable levels of CPU.

## Why It Matters
Basic Droplets target workloads with low thread utilization where paying for dedicated threads wastes resources. By offering efficient CPU usage at lower cost, DigitalOcean enables cost savings for applications with spiky or variable CPU demand, such as development environments, CI/CD runners, and intermittent batch processing. The tradeoff is reduced performance under sustained heavy load compared to General Purpose or CPU-Optimized configurations.

## Friction
Basic Droplets may not satisfy workloads requiring consistent, predictable CPU performance under sustained load. Users requiring guaranteed CPU performance may prefer General Purpose Droplets despite the higher cost. This atom does not distinguish between Regular and Premium CPU architecture variants within Basic Droplets, which may affect performance-per-dollar for latency-sensitive applications.