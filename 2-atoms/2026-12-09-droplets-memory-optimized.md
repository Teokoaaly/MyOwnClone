--- 
id: 2026-12-09-droplets-memory-optimized 
type: atom 
certainty: solid 
sources: [sources/2026-12-09-droplets.md] 
links: ["[[2026-12-09-droplets-basic]]", "[[2026-12-09-droplets-general-purpose"]] 
--- 

## Claim
Memory-Optimized Droplets provide 8 GiB RAM for each vCPU. The additional memory can help you avoid excessively swapping to disk or getting out-of-memory errors, both of which significantly impact your application's performance and stability. Memory-Optimized Droplets use NVMe SSDs which deliver better disk performance for workloads that involve a large number of transactions.

## Why It Matters
Memory-Optimized Droplets are designed for memory-intensive workloads such as databases, caching layers, in-memory analytics, and large-scale data processing where the 8 GiB RAM per vCPU ratio prevents OOM errors and reduces swapping to disk. The NVMe SSD backing provides disk I/O performance suitable for transaction-heavy applications. This configuration is ideal for workloads that have high memory requirements relative to CPU needs, such as PostgreSQL, Redis, and other in-memory data stores.

## Friction
[[2026-12-09-droplets-general-purpose]] General Purpose Droplets have a balanced memory-to-CPU ratio, which may provide too little memory for genuinely memory-intensive workloads, creating risk of OOM errors. [[2026-12-09-droplets-storage-optimized]] Storage-Optimized Droplets also use NVMe SSDs but tuned for database workloads, creating overlap with Memory-Optimized Droplets' use case. Choosing between them depends on whether the primary constraint is memory intensity (favor Memory-Optimized) or I/O intensity (favor Storage-Optimized), and the 8 GiB per vCPU ratio may not scale optimally for all database workloads.