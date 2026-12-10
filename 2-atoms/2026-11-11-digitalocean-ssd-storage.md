---
id: 2026-11-11-digitalocean-ssd-storage
type: atom
certainty: solid
sources: [sources/2026-11-11-digitalocean-droplets.md]
links: ["[[2026-11-11-digitalocean-droplet-definition]]", "[[2026-11-11-digitalocean-iaas]]"]
---

## Claim

All Droplets use high-performance SSDs for storage, ensuring fast disk I/O, which is crucial for application performance. For additional storage, you can use DigitalOcean Volumes Block Storage.

## Why It Matters

SSD storage is a baseline performance requirement for nearly all production workloads. The guarantee that all Droplets include SSDs (not spinning disks or older SSD generations) sets a minimum performance floor that simplifies performance planning — developers don't need to provision separate storage or worry about I/O bottlenecks from the base storage. DigitalOcean Volumes provide a pathway for additional block storage needs beyond the base Droplet disk.

## Friction

> While all Droplets use SSDs, the capture does not distinguish between SSD generations (SATA vs. NVMe), capacity tiers, or whether NVMe is available only on certain Droplet types (Storage-Optimized explicitly uses NVMe, while other types may use SATA SSDs). The performance characteristics of the base Droplet disk vary significantly by type, and the Volumes Block Storage pricing and performance are not detailed in the source, leaving unanswered questions about cost-effective storage scaling.

---