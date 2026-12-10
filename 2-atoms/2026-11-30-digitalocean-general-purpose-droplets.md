--- 
id: 2026-11-30-digitalocean-general-purpose-droplets
type: atom
certainty: solid
sources: [sources/2026-11-30-digitalocean-droplets-pricing.md]
links: ["[[2026-11-30-digitalocean-per-second-billing]]", "[[2026-11-30-digitalocean-cpu-optimized-droplets]]"]
--- 
## Claim
General Purpose Droplets have a balanced ratio of memory to dedicated CPU, suitable for a wide variety of production workloads. They're best for general purpose workloads that require dedicated computer power. The Premium variant of General Purpose Droplets also provides up to 10Gbps outbound network speeds and NVMe SSDs.

## Why It Matters
General Purpose Droplets provide the most versatile Droplet type, balancing memory and CPU for a broad range of production workloads such as web servers, databases, development environments, and enterprise applications. The balanced ratio avoids the memory pressure of CPU-Optimized Droplets and the CPU pressure of Memory-Optimized Droplets. The Premium variant's NVMe SSDs and 10Gbps network make these suitable for database workloads and high-throughput services that require both memory capacity and I/O performance.

## Friction
The balanced memory-to-CPU ratio is a compromise that may not be optimal for any specific workload class — memory-intensive applications may still feel constrained, and CPU-intensive applications may need the dedicated cores of CPU-Optimized Droplets. Premium variants add cost without a clear upgrade path for users who start Regular and later need the performance features of Premium. This atom does not differentiate workload patterns that favor 1:vCPU vs. 2:vCPU configurations within the General Purpose family.