--- 
id: 2026-12-09-droplets-cpu-optimized 
type: atom 
certainty: solid 
sources: [sources/2026-12-09-droplets.md] 
links: ["[[2026-12-09-droplets-basic]]", "[[2026-12-09-droplets-general-purpose"]] 
--- 

## Claim
CPU-Optimized Droplets provide a 2:1 ratio of memory to CPU. This configuration with fast (2.6GHz+), dedicated vCPUs is optimal for applications that demand fast, consistent performance such as media streaming, gaming and data analytics. The Premium variant of CPU-Optimized Droplets also provides up to 10Gbps outbound network speeds and NVMe SSDs.

## Why It Matters
CPU-Optimized Droplets deliver the performance-per-dollar for compute-intensive workloads that require fast, consistent CPU performance. The 2:1 memory-to-CPU ratio is optimized for scenarios where CPU is the primary bottleneck, and the Premium variant's additional network and storage capabilities extend its suitability to media production, gaming servers, and real-time analytics pipelines. Users get dedicated vCPU resources without over-provisioning memory.

## Friction
[[2026-12-09-droplets-basic]] Basic Droplets use older generation hardware with variable CPU, while CPU-Optimized Droplets guarantee dedicated 2.6GHz+ vCPUs, creating a performance gap for latency-sensitive applications. [[2026-12-09-droplets-v5]] v5 Droplets (5th Gen AMD EPYC) require newer hardware support; workloads needing AVX-512 or specific EPYC instructions may be constrained to v5 types, creating cost and compatibility friction with older generation types. The Premium price premium may not be justified for workloads that don't consistently utilize the dedicated CPU performance.