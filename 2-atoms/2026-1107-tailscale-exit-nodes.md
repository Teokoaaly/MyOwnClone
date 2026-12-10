---
id: 2026-1107-tailscale-exit-nodes
type: atom
certainty: solid
sources: [sources/2026-11-07-tailscale-docs.md]
links: ["[[2026-1107-tailscale-subnet-routers]]", "[[2026-1107-tailscale-zero-trust-connectivity]]"]
---

## Claim

Route all internet traffic through a specific device on your network.

## Why It Matters

The exit node definition is the counterpart to subnet routers. Like the subnet router definition, this phrase survives across multiple captures with identical wording, confirming it as stable page text rather than render output. For the network axis, exit nodes provide a single auditable point of egress, while subnet routers provide a substitute for publishing ports. The distinction matters: exit node = all traffic through one device; subnet router = selective subnet access without port publishing. Neither description covers the operational details (authentication, protocols, bandwidth accounting, node limits) that live on the feature-specific pages.

---