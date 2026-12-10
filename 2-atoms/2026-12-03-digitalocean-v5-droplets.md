---
id: 2026-12-03-digitalocean-v5-droplets
type: atom
certainty: solid
sources: [sources/2026-12-03-digitalocean-droplets-pricing.md]
links: ["[[2026-12-03-digitalocean-per-second-billing]]", "[[2026-12-03-digitalocean-general-purpose-droplets]]"]
---
## Claim
v5 Droplets are workload-optimized compute powered by 5th Gen AMD EPYCTM processors. Shared v5 Droplets are designed for bursty, variable work that doesn't need guaranteed access to a dedicated core at all times, so you pay only for the compute you need. General Purpose v5 Droplets provide guaranteed, dedicated CPU with memory ratios from 2x to 8x per vCPU.

## Why It Matters
v5 Droplets represent the latest generation of DigitalOcean's CPU infrastructure, offering improved performance per clock cycle and enhanced efficiency over previous generations. The shared v5 model provides cost savings for intermittent workloads, while General Purpose v5 offers the consistency of dedicated CPU for production workloads.

## [FRICTION]
> [[2026-12-03-digitalocean-basic-droplets]] and [[2026-12-03-digitalocean-cpu-optimized-droplets]] use older generation hardware. Workloads requiring the 5th Gen AMD EPYC architecture or specific AVX-512 instructions may be constrained to v5 types, creating a cost and compatibility friction: newer hardware demands a premium, but older generation types may not support required instruction sets or performance characteristics.