---
id: 2026-1202-tailscale-expand-tailnet
type: atom
certainty: solid
sources: [sources/2026-12-02-tailscale-docs.md]
links: ["[[2026-1101-tailscale-subnet-routers-para-alcanzar-subredes-sin-publicar-puertos]]", "[[2026-1107-tailscale-exit-nodes]]"]
---
## Claim
The "Expand your tailnet" section covers subnet routers, exit nodes, Docker integration, logging overview, integrations with various servers/services/devices, and automations via infrastructure-as-code providers, webhooks, and other integrations.

## Why It Matters
Subnet routers and exit nodes extend the private network to off-network devices and route internet traffic respectively, while Docker integration and automations enable operationalization of Tailscale within CI/CD pipelines and containerized environments, transforming the tailnet from a simple access layer into a extensible network foundation.

## [FRICTION]
> [[2026-1101-tailscale-subnet-routers-para-alcanzar-subredes-sin-publicar-puertos]] and [[2026-1107-tailscale-exit-nodes]] the definitions of subnet routers and exit nodes appear with literally identical phrasing across multiple captures, confirming they are stable page text rather than render artifacts. However, the "Expand your tailnet" section presents these as distinct features without clearly differentiating their use cases, creating a friction where users may confuse when to use a subnet router versus an exit node for their specific networking requirements.