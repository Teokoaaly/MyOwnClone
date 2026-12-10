---
id: 2026-12-01-azure-architecture-tech-choices
type: atom
certainty: solid
sources: [sources/2026-12-01-azure-architecture.md]
links: ["[[2026-1031-azure-architecture-center]]", "[[2026-1109-azure-architecture-center-design-areas]]"]
---

## Claim
The Azure Architecture Center's "Make technology choices" section enables architects to compare and select the right Azure services for their workload, but omits embedded pricing tables, requiring cost extrapolation from external sources.

## Why It Matters
Architects can evaluate services based on functional fit and architectural alignment without price bias, but must subsequently research costs through Azure's pricing pages or cost-management tools, creating a two-step design-to-budget workflow that can introduce delay or mismatch between architectural intent and financial reality.

## [FRICTION]
> [[2026-1031-azure-architecture-center]] documents the same pricing omission from the perspective of the center's overall structure, stating that cost information lives in separate sections ("Pricing information" and "Cost management & billing") rather than within the Architecture Center itself. This atom complements that observation by focusing on the technology-choice process itself: both atoms confirm that Microsoft deliberately separates the *cómo construir* layer from the *cuánto cuesta* layer, and neither serves as a substitute for the other.