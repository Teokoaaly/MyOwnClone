---
id: 2026-1107-tailscale-subnet-routers
type: atom
certainty: solid
sources: [sources/2026-11-07-tailscale-docs.md]
links: ["[[2026-1107-tailscale-exit-nodes]]", "[[2026-1107-tailscale-zero-trust-connectivity]]"]
---

## Claim

Use subnet routers to give devices outside your local network access to services within specific subnets. Extend your private network with Tailscale.

## Why It Matters

This is the definitive definition of subnet routers in the docs. A friction pattern observed across multiple captures (2026-11-02 through 2026-11-05) is that the two key definitions — subnet routers and exit nodes — appear with literally identical phrasing across captures, confirming they are stable page text rather than render artifacts. For the network axis of the vault, subnet routers serve as the substitute for publishing ports: they let you extend your private network to off-network devices without opening inbound ports. The operational details (which subnets, which protocols, bandwidth limits, node counts) are not in this high-level description and must be sought on the specific feature pages the index promises.

---