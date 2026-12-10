--- 
id: 2026-12-09-droplets-basic 
type: atom 
certainty: solid 
sources: [sources/2026-12-09-droplets.md] 
links: ["[[2026-12-09-droplets-per-second-billing]]", "[[2026-12-09-droplets-cpu-optimized"]] 
--- 

## Claim
Basic Droplets have the most efficient CPU usage at a lower cost for workloads that underuse dedicated threads. They're ideal for bursty applications that can handle variable levels of CPU.

## Why It Matters
Basic Droplets target workloads with low thread utilization where paying for dedicated threads wastes resources. By offering efficient CPU usage at lower cost, DigitalOcean enables cost savings for applications with spiky or variable CPU demand, such as development environments, CI/CD runners, and intermittent batch processing. The tradeoff is reduced performance under sustained heavy load compared to General Purpose or CPU-Optimized configurations.

## Friction
[[2026-12-09-droplets-per-second-billing]] per-second billing exposes true costs for short runtimes, while Basic Droplets use monthly bundled caps that abstract granularity behind fixed limits, making direct cost comparison difficult for mixed workloads. [[2026-12-09-droplets-cpu-optimized]] CPU-Optimized Droplets guarantee dedicated 2.6GHz+ vCPUs and NVMe SSDs (Premium), creating a cost/performance trade-off for compute-bound workloads that may outgrow Basic Droplet capabilities.