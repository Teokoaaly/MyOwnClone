---
id: 2026-12-09-azure-architecture-center-operationalize
type: atom
certainty: solid
sources: [sources/2026-12-09-architecture.md]
links: ["[[2026-12-01-azure-architecture-ai-entry]]", "[[2026-12-01-azure-architecture-tech-choices]]"]
---
## Claim
The "Operationalize application and AI workloads" design area provides guidance on applying DevOps, MLOps, and GenAIOps practices across workload lifecycles, with entry points for getting started with DevOps architecture, assessing MLOps maturity, and extending MLOps with GenAIOps.

## Why It Matters
Distinguishing between DevOps (CI/CD and delivery pipelines), MLOps (model lifecycle and compliance), and GenAIOps (generative AI-specific operations) gives architects a clear taxonomy for operational practices. The three entry points support progressively deeper engagement: starting with DevOps fundamentals, evaluating MLOps maturity, and then extending with generative AI operations — ensuring architects can align operational strategy with their current stage of cloud maturity.

## [FRICTION]
> [[2026-12-01-azure-architecture-ai-entry]] addresses the AI entry point earlier in the lifecycle (choosing AI services and baseline architecture), while this atom addresses the operationalization phase. Both can coexist — this atom covers the "how to produce at scale" phase, while the AI entry covers the "what to build" phase — but the friction is that [[2026-12-01-azure-architecture-tech-choices]] notes the center omits embedded pricing, and cost considerations for MLOps/GenAIOps tooling (feature stores, model registries, GPU orchestration) may require external cost research parallel to the architectural guidance here, creating a two-step workflow from operational design to budget alignment.