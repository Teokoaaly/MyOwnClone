--- 
id: 2026-12-09-droplets-marketplace-apps 
type: atom 
certainty: solid 
sources: [sources/2026-12-09-droplets.md] 
links: ["[[2026-12-09-droplets-per-second-billing]]", "[[2026-12-09-droplets-v5"]] 
--- 

## Claim
DigitalOcean Marketplace 1-Click Apps charge only the underlying compute on which the app runs; there is no separate app licensing fee. The compute cost is billed as part of the Droplet pricing (per-second or monthly bundled depending on the Droplet type).

## Why It Matters
1-Click Apps simplify the deployment of popular software stacks (such as WordPress, Docker, LAMP, and more) by eliminating the need for manual setup and configuration. Since users only pay for the underlying compute resources, there is no additional cost surprise from separate app licensing fees. This model makes it easier for developers to get production-ready environments up and running quickly while maintaining cost transparency, as the total cost is predictable based on the chosen Droplet plan and billing model.

## Friction
[[2026-12-09-droplets-v5]] v5 Droplets with shared CPU may have different per-second pricing than bundled plans, and the "charge only underlying compute" model means users on monthly-capped bundles may not immediately see the per-second cost breakdown, potentially leading to underestimation of costs if workloads become short-lived. [[2026-12-09-droplets-per-second-billing]] per-second billing exposes the true cost of the underlying compute for 1-Click Apps, and users migrating from bundled plans to per-second may experience sticker shock when the app's compute costs are itemized separately from the app licensing (which is $0, but the compute cost becomes fully visible).