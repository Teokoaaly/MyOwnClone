---
id: 2026-1202-aiven-connection-pooling
type: atom
certainty: solid
sources: [sources/2026-12-02-aiven-pricing.md]
links: []
---

## Claim

Connection pooling is present across all six Aiven PostgreSQL plans (Free through Premium), but is not explicitly highlighted or differentiated in the Free and Developer plan documentation. While the feature exists at all tiers, Free and Developer users must look beyond the plan cards to discover it.

## Why It Matters

Connection pooling can significantly reduce resource consumption and improve throughput for workloads with many concurrent connections. The fact that it's available even on Free plans is notable compared to vendors that restrict pooling to higher tiers. However, the lack of explicit disclosure for Free/Developer creates a discovery gap that can lead to unexpected capacity issues when scaling.

## 2026-12-02 — initial capture

Source: `sources/2026-12-02-aiven-pricing.md`. Connection pooling is marked as present across all plans in the features table, but the plan cards for Free and Developer do not call it out explicitly. Users on Free/Developer plans should verify pooling availability for their use case.
