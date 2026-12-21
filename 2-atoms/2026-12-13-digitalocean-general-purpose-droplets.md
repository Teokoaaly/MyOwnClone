---
id: 2026-12-13-digitalocean-general-purpose-droplets
type: atom
certainty: solid
sources: [sources/2026-12-13-digitalocean-pricing-droplets.md]
links: ["[[2026-12-13-digitalocean-per-second-billing]]", "\"[[2026-12-13-digitalocean-v5-droplets]]\""]
---

## Claim

General Purpose Droplets have a balanced ratio of memory to dedicated CPU, suitable for a wide variety of production workloads. The Premium variant also provides up to 10Gbps outbound network speeds and NVMe SSDs.

## Why It Matters

General Purpose Droplets offer the versatile compute configuration that covers the broadest range of production use cases, from web servers to databases, while the Premium tier's enhanced network and storage make them suitable for demanding workloads that require both compute performance and I/O throughput.

## [FRICTION]

> [[2026-12-13-digitalocean-per-second-billing]] bills per-second with a 60-second minimum, while General Purpose Droplets use monthly-capped bundled plans. Workloads with highly variable or very short runtimes benefit from per-second billing, while consistently long-running general workloads may be more cost-effective under the monthly-capped General Purpose model. Customers must balance the need for dedicated CPU against the cost predictability of bundled pricing, particularly when comparing across droplet generations.