---
id: 2026-1107-tailscale-manage-users
type: atom
certainty: solid
sources: [sources/2026-11-07-tailscale-docs.md]
links: ["[[2026-1107-tailscale-manage-organization]]", "[[2026-1107-tailscale-zero-trust-connectivity]]"]
---

## Claim

Invite users, assign or change user roles, remove users, and quickly switch between accounts.

## Why It Matters

This is the concrete implementation of Tailscale's identity-based model. The operations — invite, role change, remove, account switch — are the mechanisms by which the Zero Trust boundary is enforced in practice. Role-based access control is how the platform moves from "identity claims" to "actual access decisions." The friction gap: the docs mention role assignment but don't detail the role hierarchy, permission sets, or how roles map to subnet router/exit node access. Those mappings are on the ACL/permissions feature page.

---