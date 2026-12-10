---
id: 2026-11-29-digitalocean-v5-droplets
type: atom
certainty: solid
sources: [sources/2026-11-29-digitalocean-droplets-pricing.md]
links: ["[[2026-11-29-digitalocean-per-second-billing]]", "[[2026-11-29-digitalocean-bundled-plans]]"]
---
## Claim
v5 Droplets are workload-optimized compute powered by 5th Gen AMD EPYC processors, designed for bursty, variable work that doesn't need guaranteed dedicated core access at all times.

## Why It Matters
v5 introduces a new pricing model billed on actual hours used each month with no 672-hour cap, contrasting with Bundled Plans that have monthly caps. General Purpose v5 provides dedicated CPU with memory ratios from 2x to 8x per vCPU, offering a middle ground between shared and fully dedicated resources.

## [FRICTION]
> [[2026-11-29-digitalocean-per-second-billing]] bills per-second with 60-second minimum, while v5 Droplets bill actual hours used with no cap. The two models serve different use cases: per-second is optimal for short, intermittent bursts, while hourly billing without a cap suits longer-running variable workloads. Customers must choose based on their workload patterns without a unified pricing framework across droplet generations.