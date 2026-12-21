---
id: 2026-12-20-tailscale-subnet-routers
type: atom
certainty: solid
sources: [sources/2026-12-20-docs-tailscale-docs-12.md]
links: ["[[2026-11-09-tailscale-whatis]]", "[[2026-12-13-tailscale-core-value]]"]
---

## Claim
Tailscale uses subnet routers.

## Why It Matters
Subnet routers extend the Tailscale mesh to on-premises networks, allowing devices on local networks to communicate securely as if they were on the same LAN. This enables seamless integration of branch offices, data centers, and existing network infrastructure into the Tailscale overlay without reconfiguring applications.

## [Friction]
> [[2026-12-13-tailscale-core-value]] claims Tailscale connects "Edge & IoT devices" but does not explicitly mention subnet routers. The 2026-12-20 docs capture introduces subnet routers as a specific technical mechanism. Both can be true: subnet routers are one way to extend the network, but the core value proposition covers connectivity categories without detailing every technical component. Marcado para juicio humano, no auto-resuelto.