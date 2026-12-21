---
id: 2026-12-13-tailscale-get-started
type: atom
certainty: solid
sources: [sources/2026-12-13-tailscale-docs.md]
links: ["[[2026-12-13-tailscale-core-value]]", "[[2026-11-09-tailscale-whatis]]"]
---

## Claim

The "Get Started" section guides users to install Tailscale, create a network, and invite their team as the primary onboarding flow.

## Why It Matters

This onboarding flow is the entry point for all subsequent Tailscale usage. A new user must install the client, authenticate, and establish a tailnet before accessing any resources. The simplicity of "install + create network + invite teammates" lowers the barrier to entry compared to traditional VPN deployment, which typically requires server setup, certificate management, and client configuration per platform. However, the friction point is that this initial flow does not surface device management or access control policies — those are separate sections ("Manage your tailnet," "Expand your tailnet") that users discover only after onboarding, creating a potential gap where teams start using Tailscale without understanding the full administrative surface area.

> [[2026-11-09-tailscale-whatis]] describes the crypto identity and WireGuard underpinnings, but does not address the practical onboarding steps. The 2026-12-13 capture makes the install-create-invite flow explicit as the gateway to the rest of the documentation. Both statements are compatible: the technical underpinning enables the simple onboarding, but the onboarding flow itself is a distinct user experience concern. Marcado para juicio humano, no auto-resuelto.