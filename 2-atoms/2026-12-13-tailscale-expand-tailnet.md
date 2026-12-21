---
id: 2026-12-13-tailscale-expand-tailnet
type: atom
certainty: solid
sources: [sources/2026-12-13-tailscale-docs.md]
links: ["[[2026-12-13-tailscale-docs-structure]]", "[[2026-1206-tailscale-automations]]"]
---

## Claim

The "Expand your tailnet" section covers subnet routers, exit nodes, Docker container integration, logging overview, integrations, and automations as advanced features for extending the tailnet beyond basic device connectivity.

## Why It Matters

After onboarding and basic management, operators extend the tailnet using these features: subnet routers give outside devices access to specific subnets, exit nodes route all internet traffic through a specific device, Docker integration allows running Tailscale inside containers, logging overview provides insight into tailnet activity, integrations connect Tailscale with external services, and automations enable programmatic management via IaC providers and webhooks. This section is where the platform moves from "basic connectivity" to "specialized network configuration." The friction point is that these features are intermixed in the documentation without clear separation of operational concerns — for example, logging and automations both involve programmatic access but through different mechanisms (logs vs. IaC/webhooks), and users must read across multiple subsections to build a complete picture of their tailnet's operational posture.

> [[2026-12-13-tailscale-docs-structure]] places this section in the information architecture after "Manage your tailnet," and [[2026-1206-tailscale-automations]] specifically covers the automations subset. The expansion claim is broader than the automations atom: it includes subnet routers, exit nodes, Docker, and logging as distinct features that are each worthy of their own atomic treatment, but are grouped here for discoverability. Both can be true — the automations atom drills into one feature, while this atom survey the whole expansion landscape. Marcado para juicio humano, no auto-resuelto.