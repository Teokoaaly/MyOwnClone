---
id: 2026-11-30-backblaze-b2-storage-clases
type: atom
certainty: solid
sources: [sources/2026-11-30-backblaze-b2-pricing.md]
links: ["[[2026-11-30-backblaze-b2-sin-minimo]]", "[[2026-11-30-backblaze-b2-overdrive]]"]
---

## Claim
B2 organizes storage into four classes: Always-hot object storage, Active archive (low egress, rare deletion), Backup & DR (retention-based churn), and Application storage (frequent reads and deletes). A Custom class allows tuning starting from neutral.

## Why It Matters
Different workloads have different access patterns. Choosing the right storage class can optimize costs — active archives and backup/DR workloads benefit from lower rates, while application storage with frequent reads/write s may have different pricing. The Custom class provides a neutral starting point for workload-specific tuning.
