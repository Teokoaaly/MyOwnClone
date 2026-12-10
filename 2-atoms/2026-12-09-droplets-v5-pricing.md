--- 
id: 2026-12-09-droplets-v5-pricing 
type: atom 
certainty: solid 
sources: [sources/2026-12-09-droplets.md] 
links: ["[[2026-12-09-droplets-v5]]", "[[2026-12-09-droplets-per-second-billing"]] 
--- 

## Claim
v5 Droplets are priced per-increment on the Control Panel, showing the per-increment price of vCPU, RAM, and boot disk for greater cost transparency. The resources combine into a single line on the invoice for simplicity, even though they are configured independently.

## Why It Matters
Per-increment pricing on the Control Panel gives users cost visibility into each resource component (vCPU, RAM, boot disk) before finalizing a v5 Droplet configuration. This transparency helps users optimize their resource mix and understand the cost trade-offs between CPU, memory, and storage. However, the single-line invoice item simplifies billing at the expense of granular monthly cost breakdown, meaning users who need detailed per-resource cost tracking must rely on the Control Panel preview rather than the invoice.

## Friction
[[2026-12-09-droplets-per-second-billing]] per-second billing at the individual increment level creates a different cost calculus than monthly-capped bundled plans, and users migrating between pricing models may find the per-increment preview prices do not directly translate to actual monthly spend. [[2026-12-09-droplets-v5]] v5 Droplets billed on actual hours used (not capped at 672 hours) versus Bundled Plan Droplets with monthly caps represents a fundamental pricing model choice that affects cost predictability and requires users to model their expected usage hours against the 672-hour monthly cap threshold.