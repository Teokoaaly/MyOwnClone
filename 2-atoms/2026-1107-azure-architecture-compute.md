---
id: 2026-1107-azure-architecture-compute
type: atom
certainty: solid
sources: [raw/articles/2026-11-07-azure-architecture.md]
links: ["[[2026-1107-azure-architecture-frameworks]]", "[[2026-1107-azure-architecture-get-started]]"]
---
## Claim
The Azure Architecture Center provides a design area for Azure compute solutions, offering architectures, solution ideas, guides, and technology choices including getting started with compute architecture design, choosing an Azure compute service, and the Azure VM baseline architecture.

## Why It Matters
Compute is the foundation of most workloads; having reference architectures for VMs, containers, and serverless options helps architects select the right abstraction level and optimize cost vs. performance.

## [FRICTION]
The atom bundles VM baseline, containers, and serverless under one "compute" claim. In practice, the design patterns for each differ significantly (e.g., VM scaling vs. container orchestration vs. function cold start). Separating these may be warranted if the analysis goes beyond high-level categorization.