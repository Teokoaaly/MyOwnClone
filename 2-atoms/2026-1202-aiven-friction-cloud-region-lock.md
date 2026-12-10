---
id: 2026-1202-aiven-friction-cloud-region-lock
type: atom
certainty: solid
sources: [sources/2026-12-02-aiven-pricing.md]
links: []
---

## Claim

Free and Developer plans cannot select a specific cloud or region, limiting flexibility for workloads with geographic or compliance requirements. This restriction means users on these tiers must accept whatever default region Aiven assigns, which may not match their data residency or latency needs.

## Friction

This lock-in to default regions creates a flexibility barrier for developers and small projects that may have evolving deployment needs. Migrating to a different region later requires plan upgrade to Hobbyist or higher, adding cost and operational overhead.

## 2026-12-02 — initial capture

Source: `sources/2026-12-02-aiven-pricing.md`. Free and Developer plans explicitly state "Cannot select a specific cloud or region" in their plan cards. Hobbyist and above support region selection. This friction affects developers building applications with specific data residency requirements on the Free or Developer tiers.
