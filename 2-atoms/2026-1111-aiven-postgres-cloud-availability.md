---
id: 2026-1111-aiven-postgres-cloud-availability
type: atom
certainty: solid
sources: [sources/2026-11-11-aiven-pricing.md]
links: ["[[2026-1109-aiven-escalera-de-precios-postgresql]]"]
---

## Claim

PostgreSQL plan cloud/region availability varies significantly: Free and Developer are limited to DigitalOcean only; Hobbyist adds Google Cloud and OVH; Startup expands to Amazon Web Services, DigitalOcean, Google Cloud, Microsoft Azure, OVH, and UpCloud; Business and Premium include all seven clouds including AWS, Azure, and UpCloud.

## Why It Matters

Workloads with specific compliance, data locality, or multi-cloud requirements must select at least the Startup tier to access AWS or Azure. Free and Developer tiers are constrained to single-cloud (DigitalOcean) environments, limiting their use to localized or non-production workloads.

## [FRICTION]

> [[2026-1109-aiven-escalera-de-precios-postgresql]] lists the same cloud progression from Free → Premium, confirming the tier-to-cloud mapping is consistent across captures. No contradiction — both atoms describe the same feature gradient.