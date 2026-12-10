--- 
id: 2026-11-30-digitalocean-v5-droplets
type: atom
certainty: solid
sources: [sources/2026-11-30-digitalocean-droplets-pricing.md]
links: ["[[2026-11-30-digitalocean-per-second-billing]]", "[[2026-11-30-digitalocean-cpu-optimized-droplets]]"]
--- 
## Claim
v5 Droplets are workload-optimized compute powered by 5th Gen AMD EPYCTM processors, designed to deliver higher performance for demanding workloads such as compute-intensive video/audio transcoding, agentic platforms, AI/ML tools, and high-traffic distributed applications.

## Why It Matters
v5 Droplets provide the latest AMD server silicon with improved instructions per cycle and memory bandwidth compared to prior generations. The workload-optimized design means configurations are tuned for specific use patterns: Shared v5 Droplets are designed for bursty, variable work where dedicated core access is not guaranteed at all times, while General Purpose v5 Droplets provide guaranteed, dedicated CPU with memory ratios from 2x to 8x per vCPU. This generation introduces meaningful performance improvements for AI/ML inference, video transcoding, and high-traffic web serving compared to v4 Droplets.

## Friction
The Shared v5 Droplet model, where dedicated core access is not guaranteed at all times, may not be suitable for workloads requiring consistent performance or low-latency response times. The price premium for v5 generation may not be justified for workloads that are not specifically optimized for the new instruction sets or memory bandwidth. This atom does not address the AMD platform compatibility considerations for certain AI/ML frameworks that may have stronger NVIDIA optimization.