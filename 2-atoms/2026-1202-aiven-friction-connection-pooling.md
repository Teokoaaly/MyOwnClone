---
id: 2026-1202-aiven-friction-connection-pooling
type: atom
certainty: solid
sources: [sources/2026-12-02-aiven-pricing.md]
links: []
---

## Claim

Connection pooling is present across all six Aiven PostgreSQL plans but is not explicitly highlighted in the Free and Developer plan cards. While the feature exists at all tiers, Free and Developer users may remain unaware of its availability, potentially leading to suboptimal connection management.

## Friction

The disconnect between the feature being technically present and being functionally invisible in the Free/Developer UX creates a discovery gap. Workloads with many concurrent connections on Free/Developer plans may experience performance issues that could be mitigated by connection pooling, but users must either upgrade or seek external documentation to learn about the feature.

## 2026-12-02 — initial capture

Source: `sources/2026-12-02-aiven-pricing.md`. Connection pooling listed as present across all plans in the features table, but absent from Free/Developer plan card descriptions. Users on these tiers may need to consult full feature documentation to discover pooling availability.
