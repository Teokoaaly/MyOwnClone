---
id: 2026-12-08-digitalocean-general-purpose-droplets
type: atom
certainty: solid
sources: [sources/2026-12-08-digitalocean-droplets-pricing.md]
links: ["[[2026-12-08-digitalocean-per-second-billing]]", "[[2026-12-08-digitalocean-v5-droplets]]"]
---
## Claim
General Purpose Droplets have a balanced ratio of memory to dedicated CPU, suitable for a wide variety of production workloads. They're best for general purpose workloads that require dedicated computer power. The Premium variant of General Purpose Droplets also provides up to 10Gbps outbound network speeds and NVMe SSDs.

## Why It Matters
General Purpose Droplets provide a balanced compute configuration that suits most production workloads. The Premium variant's enhanced network and storage capabilities extend their suitability to more demanding applications without requiring a separate specialized droplet type.

## [FRICTION]
> [[2026-12-08-digitalocean-per-second-billing]] bills per-second with a 60-second minimum, while General Purpose Droplets use monthly-capped bundled plans. Workloads with highly variable or very short runtimes benefit from per-second billing, while consistently long-running workloads may be more cost-effective under the monthly-capped General Purpose model. The Premium variant's higher cost must be weighed against the balanced performance it provides for general production use.