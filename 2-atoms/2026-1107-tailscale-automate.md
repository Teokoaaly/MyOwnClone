---
id: 2026-1107-tailscale-automate
type: atom
certainty: solid
sources: [sources/2026-11-07-tailscale-docs.md]
links: ["[[2026-1107-tailscale-docker]]", "[[2026-1107-tailscale-use-cases]]"]
---

## Claim

Automate your tailnet using infrastructure-as-code providers, webhooks, and other integrations.

## Why It Matters

Automations is the sixth and final entry in the "Expand your tailnet" section, grouping IaC providers, webhooks, and other integrations together. This suggests the automation story is modular — you can pick an IaC provider (Terraform, etc.), hook into webhooks for events, or use other integrations. The high-level listing doesn't specify which providers are supported or what webhook events are available; those details live on the integrations feature page and the automations page, which are separate captures. What's clear is that automation is treated as a first-class category alongside networking (subnet routers, exit nodes), containerization (Docker), observability (logging), and identity/access management.

---