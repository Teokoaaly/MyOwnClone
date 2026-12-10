---
id: 2026-12-03-digitalocean-marketplace-apps
type: atom
certainty: solid
sources: [sources/2026-12-03-digitalocean-droplets-pricing.md]
links: ["[[2026-12-03-digitalocean-per-second-billing]]", "[[2026-12-03-digitalocean-general-purpose-droplets]]"]
---
## Claim
DigitalOcean Marketplace 1-Click Apps charge only for the underlying compute on which the app runs. The app itself is not separately billed; customers pay only for the droplet resources consumed.

## Why It Matters
This simplifies pricing for marketplace applications, as customers don't need to understand separate app licensing fees. The total cost is the sum of compute (droplet) costs plus any marketplace-specific fees that may be bundled or itemized.

## [FRICTION]
> [[2026-12-03-digitalocean-per-second-billing]] means the compute cost for 1-Click Apps is billed per-second, which can be cheaper or more expensive than traditional monthly pricing depending on workload pattern. Users accustomed to monthly budgeting may find per-second costs less predictable, and the "compute only" model may obscure other marketplace fees or subscription costs that some ISVs embed differently.