---
id: 2026-12-04-tailscale-expand-tailnet
type: atom
certainty: tentative
sources: [sources/2026-12-04-tailscale-docs.md]
links: ["[[2026-1107-tailscale-logging]]", "[[2026-1105-tailscale-sexta-captura-sin-cifras-de-precio-ni-plan]]"]
---

## Claim

Tailscale extends the tailnet beyond the local network via subnet routers, exit nodes, Docker integration, logging infrastructure, third-party integrations, and automations — each expansion point is a configurable service within the tailnet.

## Why It Matters

Every expansion point (subnet routers, exit nodes, etc.) introduces new surface area that must be accounted for in threat modeling and cost assessment. The vault already documents that Tailscale KB contains no pricing data — any cost model must pull from out-of-KB sources, and each expansion point should be tracked as a separate atom for friction checking.
