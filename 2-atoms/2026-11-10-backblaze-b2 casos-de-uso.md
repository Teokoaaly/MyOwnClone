---
id: 2026-11-10-backblaze-b2 casos-de-uso
type: atom
certainty: solid
sources: [sources/2026-11-10-backblaze-cloud-storage-pricing.md]
links: ["[[2026-1031-proton-business-workspace-standard-12-99]]", "[[2026-1102-backblaze-b2-egreso-gratis-hasta-3x-y-0-01-por-gb]]"]
---
## Claim
Backblaze B2 Cloud Storage is organized into three primary use cases: Active Archive (low egress, rare deletion), Backup & DR (retention-based churn), and Application Storage (frequent reads and deletes). Each use case maps to different product tiers (base B2, Overdrive, or B2 for Neoclouds) depending on performance and egress requirements.

## Why It Matters
The use case categorization helps users select the appropriate B2 tier for their specific workload. Active archive workloads benefit from the low-cost base B2 tier at $6.95/TB/mo with free egress up to 3x storage. Backup & DR scenarios leverage the retention-based churn model and free transactions. Application storage with frequent reads and deletes may require B2 Overdrive's terabit speed at exabyte scale and dedicated vaults with private networking. This framework, visible on the pricing page from 10-31 through 11-10, provides a structured way to match product features to operational needs.

## [FRICTION]
> Ninguna. La categorización por casos de uso (active archive, backup & DR, application storage) se mantiene consistente en todas las capturas consecutivas desde el 10-31 al 11-10, confirmando que es un elemento de diseño intencional y no variable diaria.