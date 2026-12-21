---
id: 2026-12-20-tailscale-exit-nodes
type: atom
certainty: solid
sources: [sources/2026-12-20-docs-tailscale-docs-12.md]
links: ["[[2026-11-09-tailscale-whatis]]", "[[2026-12-13-tailscale-core-value]]"]
---

## Claim
Tailscale provides exit nodes.

## Why It Matters
Exit nodes allow Tailscale traffic to be egressed through a trusted exit point, enabling access to internet resources as if from the trusted network location. This is useful for remote workers who need to access region-locked services or for organizations that want to enforce DNS and routing policies through a central point.

## [Friction]
> [[2026-12-13-tailscale-core-value]] claims Tailscale connects "Edge & IoT devices" but does not explicitly mention exit nodes. The 2026-12-20 docs capture introduces exit nodes as a distinct connectivity feature. Both can be true: exit nodes serve a different purpose than edge/IoT connectivity (network egress vs. device connectivity), but they are complementary features within the Tailscale platform. Marcado para juicio humano, no auto-resuelto.