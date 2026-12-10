---
id: 20261107-digitalocean-basic-droplets
type: atom
certainty: solid
sources: [sources/2026-11-07-digitalocean-droplets-pricing.md]
links: ["[[2026-1031-digitalocean-droplets-pricing]]", "[[20261107-digitalocean-per-second-billing]]"]
---

## Claim

Basic Droplets have the most efficient CPU usage at a lower cost for workloads that underuse dedicated threads. They're ideal for bursty applications that can handle variable levels of CPU. Pricing tiers range from 512 MiB ($4/mo) to 16 GiB ($96/mo), with transfer allowances from 500 GiB to 6,000 GiB and SSD storage from 10 GiB to 320 GiB.

## Why It Matters

Basic Droplets target cost-sensitive workloads where CPU utilization is inherently low or variable — such as development environments, CI/CD runners, or occasional batch processing. The trade-off is reduced CPU performance consistency compared to General Purpose or CPU-Optimized alternatives, making them unsuitable for latency-sensitive or compute-intensive applications. The lower price point makes them accessible for personal projects and small-scale deployments where every dollar counts.

## Friction

> Basic Droplets' variable CPU model means bursty workloads that sustain high CPU usage for extended periods may experience throttling or performance degradation. This atom references price points from the 2026-11-07 capture, but DigitalOcean regularly adjusts pricing — verify current pricing against the live console before making purchasing decisions based on these figures.

---