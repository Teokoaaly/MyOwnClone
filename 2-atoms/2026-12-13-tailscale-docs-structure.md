---
id: 2026-12-13-tailscale-docs-structure
type: atom
certainty: solid
sources: [sources/2026-12-13-tailscale-docs.md]
links: ["[[2026-12-13-tailscale-core-value]]", "[[2026-12-13-tailscale-get-started]]"]
---

## Claim

The Tailscale documentation is organized into four main sections: Get Started, Manage your tailnet, Expand your tailnet, and Resources and reference, representing the information architecture for the full docs.

## Why It Matters

Structuring technical documentation into these four clusters maps to the user lifecycle: (1) Get Started onboards new users, (2) Manage your tailnet covers day-to-day administration of access and users, (3) Expand your tailnet adds advanced features like subnet routers, exit nodes, Docker integrations, logging, and automations, and (4) Resources and reference provides technical references (ACL policies, CLI, API), change logs, compliance docs, community projects, and support options. This hierarchy helps operators navigate from initial setup to ongoing management to advanced extension. The friction arises if users treat the "Expand your tailnet" section as mandatory onboarding material rather than advanced topics, or if the "Resources and reference" section is treated as a substitute for the technical reference guides that exist elsewhere (e.g., [[2026-1109-tailscale-techref]]).

> [[2026-12-13-tailscale-get-started]] describes the onboarding flow as the first step, and [[2026-12-13-tailscale-core-value]] establishes the platform positioning. The four-section structure is a documentation organization claim that is independent of both: it describes how information is layered, not what the platform does or how a user installs it. Marcado para juicio humano, no auto-resuelto.