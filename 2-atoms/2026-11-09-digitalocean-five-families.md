--- 
id: 2026-11-09-digitalocean-five-families
type: atom
certainty: solid
sources: [sources/2026-11-09-www-digitalocean-com-pricing-droplets.md]
links: ["[[2026-1031-digitalocean-droplets-pricing]]", "[[20261107-digitalocean-per-second-billing]]"]
---
## Claim
DigitalOcean Droplets pricing is organized into five families — Basic, CPU-Optimized, General Purpose, Memory-Optimized, and Storage-Optimized — each with distinct memory-to-CPU ratios and use-case targeting. Entry prices range from $4.00/mo (Basic 512 MiB) to $1,344.00/mo (Memory-Optimized 256 GiB), with top-tier prices topping at $2,096.00/mo (Storage-Optimized 256 GiB).

## Why It Matters
The five-family structure allows workload-matching: Basic for cost-sensitive bursty tasks, CPU-Optimized for latency-sensitive compute, General Purpose for balanced production workloads, Memory-Optimized for RAM-intensive applications, and Storage-Optimized for I/O-intensive workloads. The per-second billing model (60-second minimum) applies across all families, and v5 configurations add a sixth dimension with 5th Gen AMD EPYC optimization. Choosing the right family is the primary lever for cost optimization, as entry prices differ by 33x across families.

## Friction
Price ranges from the 2026-11-09 capture; verify current pricing against the live console. The five-family model may have been expanded or reorganized since this capture. v5 Droplets pricing is hourly without a 672-hour cap, unlike Bundled Plans.