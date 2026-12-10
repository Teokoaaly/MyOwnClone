--- 
id: 2026-12-09-droplets-storage-optimized 
type: atom 
certainty: solid 
sources: [sources/2026-12-09-droplets.md] 
links: ["[[2026-12-09-droplets-basic]]", "[[2026-12-09-droplets-general-purpose"]] 
--- 

## Claim
Storage-Optimized Droplets use NVMe (non-volatile memory express), which is an interface protocol explicitly built for modern SSDs. It takes advantage of parallelism to deliver disk performance that can be order of magnitude faster than regular SSDs. They are intended for I/O-intensive workloads.

## Why It Matters
Storage-Optimized Droplets deliver NVMe parallelism at a premium price, making them suitable for I/O-intensive workloads such as relational and non-relational databases, data warehousing, and other applications where disk throughput and IOPS are the primary performance bottleneck. The higher cost per GB is justified by the order-of-magnitude faster disk performance compared to regular SSDs, enabling faster data processing and reduced latency for I/O-bound applications.

## Friction
[[2026-12-09-droplets-memory-optimized]] Memory-Optimized Droplets also use NVMe SSDs but tuned for database workloads, creating overlap between the two types. [[2026-12-09-droplets-general-purpose]] General Purpose Droplets use standard SSDs, which may not provide sufficient I/O performance for truly I/O-intensive workloads. The premium price of Storage-Optimized Droplets requires careful justification; workloads with mixed I/O and memory characteristics may find neither type optimal, requiring a choice based on the dominant resource constraint.