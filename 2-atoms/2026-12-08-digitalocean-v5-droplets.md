---
id: 2026-12-08-digitalocean-v5-droplets
type: atom
certainty: solid
sources: [sources/2026-12-08-digitalocean-droplets-pricing.md]
links: ["[[2026-12-08-digitalocean-per-second-billing]]", "[[2026-12-08-digitalocean-basic-droplets]]"]
---
## Claim
v5 Droplets are workload-optimized compute powered by 5th Gen AMD EPYC processors, designed for demanding workloads such as compute-intensive video/audio transcoding, agentic platforms, AI/ML tools, and high-traffic distributed applications. They introduce a new pricing model billed on actual hours used each month with no 672-hour cap, contrasting with the bundled monthly-capped plans of earlier generations. General Purpose v5 Droplets provide guaranteed, dedicated CPU with memory ratios from 2x to 8x per vCPU, offering a middle ground between shared and fully dedicated resources. Shared v5 Droplets are designed for bursty, variable work that doesn't need guaranteed access to a dedicated core at all times, so customers pay only for the compute they need.

## Why It Matters
v5 Droplets represent the latest generation of DigitalOcean's compute infrastructure, offering significant performance improvements over previous generations. They introduce a new pricing model billed on actual hours used each month with no 672-hour cap, contrasting with the bundled monthly-capped plans of earlier generations. General Purpose v5 Droplets provide guaranteed, dedicated CPU with memory ratios from 2x to 8x per vCPU, offering a middle ground between shared and fully dedicated resources. Shared v5 Droplets are designed for bursty, variable work that doesn't need guaranteed access to a dedicated core at all times, so customers pay only for the compute they need.

## [FRICTION]
> [[2026-12-08-digitalocean-per-second-billing]] bills per-second with a 60-second minimum, while v5 Droplets bill actual hours used with no cap. The two models serve different use cases: per-second is optimal for short, intermittent bursts, while hourly billing without a cap suits longer-running variable workloads. [[2026-12-08-digitalocean-basic-droplets]] uses older generation hardware with monthly-capped bundled plans, while v5 offers 5th Gen AMD EPYC performance. Workloads requiring the latest CPU generation or specific AVX-512 features may be constrained to v5 or other optimized types, forcing a trade-off between cost (Basic/v5) and hardware capability. Customers must choose based on their workload's CPU generation requirements and billing model preferences.