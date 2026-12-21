---
id: 2026-12-20-tailscale-login-gateways
type: atom
certainty: solid
sources: [sources/2026-12-20-docs-tailscale-docs-12.md]
links: ["[[2026-11-09-tailscale-whatis]]", "[[2026-12-20-tailscale-dns-acls]]"]
---

## Claim
Tailscale offers login gateways.

## Why It Matters
Login gateways provide a secure entry point for users to access Tailscale-enabled resources without running their own exit node. This simplifies deployment for organizations that want centralized authentication and egress control without managing intermediate hosts.

## [Friction]
> [[2026-12-20-tailscale-dns-acls]] addresses DNS and ACLs as technical mechanisms for access control, while this atom focuses on login gateways as a user-facing deployment model. Both can be true: login gateways are one way to implement access control, while ACLs provide the underlying permission model. The docs capture mentions login gateways as part of the feature set alongside DNS and ACLs. Marcado para juicio humano, no auto-resuelto.