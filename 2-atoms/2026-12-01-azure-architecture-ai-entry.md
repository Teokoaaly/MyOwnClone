---
id: 2026-12-01-azure-architecture-ai-entry
type: atom
certainty: solid
sources: [sources/2026-12-01-azure-architecture.md]
links: ["[[2026-1107-azure-architecture-ai-ml]]", "[[2026-1101-azure-architecture-center-area-de-ia-con-fundry-chat-baseline]]"]
---

## Claim
The Azure Architecture Center's "Learn about AI and Machine Learning solutions" section provides a structured entry point for architects, offering guidance on getting started with AI architecture, choosing an AI service, and referencing the Microsoft Foundry chat baseline architecture as a starting point for generative AI workloads.

## Why It Matters
AI workloads introduce distinct concerns (data residency, model governance, prompt security, cost-per-token) that differ from traditional compute or data workloads. A structured entry point helps architects avoid overlooking these concerns during initial service selection and architecture design.

## [FRICTION]
> [[2026-1107-azure-architecture-operationalize]] combines DevOps, MLOps, and GenAIOps as if they are interchangeable, noting that in practice they share tooling (CI/CD) but have distinct compliance and monitoring requirements. The AI entry point in this atom does not contradict that friction but extends it earlier in the lifecycle: choosing an AI service and baseline architecture is a prerequisite step that precedes the operational practices later addressed in the operationalize atom. Both can coexist — this atom addresses the "what to build" phase, while the operationalize atom addresses the "how to produce it at scale" phase.