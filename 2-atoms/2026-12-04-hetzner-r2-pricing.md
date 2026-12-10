---
id: 2026-12-04-hetzner-r2-pricing
type: atom
certainty: solid
sources: [sources/2026-12-04-hetzner-cloud.md]
links: ["[[2026-12-04-hetzner-cloud-pricing]]", "[[2026-12-04-hetzner-cloud-security-compliance]]"]
---
## Claim
Hetzner R2 offers cloud storage with a Free tier (10 GB-month Standard Storage, 1 million Class A operations, 10 million Class B operations) and paid pricing of $0.015/GB-month, $4.50/million Class A requests, $0.36/million Class B requests, with Infrequent Access options at $0.01/GB-month and $9.00/million Class A requests.

## Why It Matters
R2's S3-compatible API and competitive pricing make it a frictionless drop-in replacement for S3 workflows, enabling cost savings for storage-intensive applications without SDK or pipeline changes.

## [FRICTION]
> Class A operations (list, get, head) at $4.50/million and Class B operations (put, post, delete) at $0.36/million may be costlier than S3 for workloads with high request volumes; the Free tier's 10 GB-month quota is modest for persistent storage use cases.
