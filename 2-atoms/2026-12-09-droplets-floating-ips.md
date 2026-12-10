--- 
id: 2026-12-09-droplets-floating-ips 
type: atom 
certainty: solid 
sources: [sources/2026-12-09-droplets.md] 
links: ["[[2026-12-09-droplets-basic]]", "[[2026-12-09-droplets-v5"]] 
--- 

## Claim
Each Droplet comes with a default public IPv4 address, and Floating IPs can be assigned to Droplets for high availability. Floating IPs can be reattached to different Droplets if the primary Droplet fails, providing network resilience.

## Why It Matters
Floating IPs enable high availability architectures by allowing traffic to be quickly redirected to a standby Droplet if the primary becomes unavailable. This is critical for production applications requiring minimal downtime. Floating IPs are particularly important for stateful applications or those with DNS requirements that cannot easily switch between IP addresses. The ability to remap Floating IPs without changing DNS records provides a fast failover mechanism.

## Friction
[[2026-12-09-droplets-per-second-billing]] per-second billing means Floating IPs add a fixed cost on top of variable compute costs, increasing the minimum monthly spend for high-availability setups (typically 2 Droplets + 1 Floating IP). [[2026-12-09-droplets-v5]] v5 Droplets with Private networking may require additional configuration to use Floating IPs effectively, creating friction for users who want to combine private network topologies with high availability patterns.