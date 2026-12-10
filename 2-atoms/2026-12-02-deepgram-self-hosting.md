---
id: 2026-12-02-deepgram-self-hosting
type: atom
certainty: solid
sources: [sources/2026-12-02-deepgram-pricing.md]
links: ["[[2026-12-02-deepgram-compliance]]", "[[2026-12-02-deepgram-voice-agent]]"]
---

## Claim
Deepgram self-hosted containers run in your own VPC or on-prem hardware and require NVIDIA GPUs. Available only on Enterprise plan for teams with data sovereignty or security requirements that rule out cloud processing. Self-hosted deployments include FIPS 140-3 images for compliance with governmental security standards.

## Why It Matters
Self-hosting enables Deepgram to be used in air-gapped or highly regulated environments where cloud processing is prohibited. The GPUs requirement means existing NVIDIA infrastructure can be leveraged, but adds operational overhead for container management and GPU allocation.

## [FRICTION]
> [[2026-1101-deepgram-enterprise-selfhost-nvidia-y-endpoint-eu]] (written 2026-11-01) states self-hosted containers require NVIDIA GPUs and are Enterprise-only for data sovereignty/security requirements. The 2026-12-02 capture confirms the offering remains unchanged, so both atoms are accurate for their capture windows — no conflict, same published capabilities.