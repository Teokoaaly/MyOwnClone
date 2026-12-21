---
id: 2026-12-20-hetzner-cloud-networks
type: atom
certainty: solid
sources: [sources/2026-12-20-cloud-hosting-provider-for-developers-teams.md]
links: ["[[2026-12-20-hetzner-cloud-api-access]]", ["[[2026-12-20-hetzner-cloud-firewalls]]"]]
---

## Claim

Networks enable servers to communicate via a private network, allowing complex network topologies such as Kubernetes clusters or privately-accessible databases. Private networking is essential for multi-tier application architectures requiring isolation from public internet access.

## Why It Matters

Private networks support secure internal communication between services, enabling architectures like Kubernetes clusters with internal load balancers, database servers isolated from public access, and service mesh configurations. This is critical for compliance-sensitive workloads and applications requiring network isolation for security or data protection reasons.

## Friction

> Network configuration may require careful planning of IP address ranges and CIDR blocks, especially in multi-cluster or cross-region setups. Integration with external DNS services or load balancers may require additional setup beyond the basic private network features provided.
---