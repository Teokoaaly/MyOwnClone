--- 
id: 2026-12-09-droplets-general-purpose 
type: atom 
certainty: solid 
sources: [sources/2026-12-09-droplets.md] 
links: ["[[2026-12-09-droplets-basic]]", "[[2026-12-09-droplets-cpu-optimized"]] 
--- 

## Claim
General Purpose Droplets have a balanced ratio of memory to dedicated CPU, suitable for a wide variety of production workloads. They're best for general purpose workloads that require dedicated computer power. The Premium variant of General Purpose Droplets also provides up to 10Gbps outbound network speeds and NVMe SSDs.

## Why It Matters
General Purpose Droplets provide a balanced compute-to-memory ratio that makes them the most versatile Droplet type, suitable for web servers, databases, development environments, and a broad range of production workloads where neither CPU nor memory is the sole bottleneck. The Premium variant's additional network bandwidth and NVMe SSD performance extend their capability to latency-sensitive applications and I/O-intensive tasks, all while maintaining the balance that makes them broadly applicable.

## Friction
[[2026-12-09-droplets-memory-optimized]] Memory-Optimized Droplets provide 8 GiB RAM per vCPU, which may provide too much memory for compute-light workloads, risking wasted resources. [[2026-12-09-droplets-storage-optimized]] Storage-Optimized Droplets use NVMe SSDs at a premium price, creating a cost trade-off decision between I/O intensity and balanced resource ratios. Users running mixed workloads must choose between the balanced General Purpose model and specialized alternatives optimized for different resource profiles.