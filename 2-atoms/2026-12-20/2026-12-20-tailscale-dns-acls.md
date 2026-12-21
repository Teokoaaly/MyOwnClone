---
id: 2026-12-20-tailscale-dns-acls
type: atom
certainty: solid
sources: [sources/2026-12-20-docs-tailscale-docs-12.md]
links: ["[[2026-11-09-tailscale-whatis]]", "[[2026-12-13-tailscale-core-value]]"]
---

## Claim
Tailscale handles DNS and implements ACLs.

## Why It Matters
Tailscale provides centralized DNS resolution within the mesh, allowing devices to address each other by hostname rather than IP. ACLs (Access Control Lists) enable granular permission control, determining which users and groups can connect to which machines and subnets, improving security posture for organizations with strict access requirements.

## [Friction]
> [[2026-12-13-tailscale-core-value]] claims Tailscale is a "Zero Trust identity-based connectivity platform" which implies identity-based access control, but does not explicitly detail DNS handling or ACL mechanics. The 2026-12-20 docs capture specifies DNS and ACLs as concrete features. Both can be true: the Zero Trust model encompasses these mechanisms, but the docs capture makes the implementation details explicit for operational clarity. Marcado para juicio humano, no auto-resuelto.