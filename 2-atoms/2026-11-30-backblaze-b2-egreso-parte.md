---
id: 2026-11-30-backblaze-b2-egreso-parte
type: atom
certainty: solid
sources: [sources/2026-11-30-backblaze-b2-pricing.md]
links: ["[[2026-11-30-backblaze-b2-egreso-3x-gratis]]", "[[2026-11-30-backblaze-b2-overdrive]]"]
---

## Claim
Egress above 3x monthly average storage is free when downloading to or through partner CDNs and compute services (Fastly, Cloudflare, bunny.net, CacheFly, CoreWeave, Equinix Metal, Vultr, phoenixNAP); otherwise overage is billed at $0.01 per GB.

## Why It Matters
The exemption depends on using a qualified partner channel — a direct API download from B2 enters the 3x bucket and then incurs overage charges. This partner-dependent policy means users who route through Cloudflare or other partners can achieve effectively unlimited free egress, while direct downloads follow the 3x then $0.01/GB rule.
