---
id: 2026-12-04-azure-architecture-center-framework-cost-separation
type: atom
certainty: solid
sources: [sources/2026-12-04-learn-microsoft-azure-architecture.md]
links: ["[[2026-12-01-azure-architecture-tech-choices]]", "[[2026-1109-azure-architecture-center-well-architected-framework]]"]
---

## Claim
The Azure Architecture Center deliberately separates architectural guidance from pricing information — the center provides design patterns, reference architectures, and service comparison without embedded cost tables, forcing architects to research prices through external Azure pricing pages or cost-management tools.

## Why It Matters
This separation means architects can evaluate services based on functional fit and architectural alignment without price bias, but it creates a two-step design-to-budget workflow: design first, cost research second. This can introduce delay or mismatch between architectural intent and financial reality, particularly for cost-sensitive workloads.

## [FRICTION]
> [[2026-12-01-azure-architecture-tech-choices]] from the 2026-12-01 capture already documented this pricing omission from the technology-choice perspective. This atom from 2026-12-04 confirms the pattern persists across captures and extends the observation to the center's overall structure, not just the technology-choices section. Both atoms agree that Microsoft intentionally separates the *cómo construir* layer from the *cuánto cuesta* layer.