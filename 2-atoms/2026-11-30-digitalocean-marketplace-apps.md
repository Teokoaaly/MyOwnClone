--- 
id: 2026-11-30-digitalocean-marketplace-apps
type: atom
certainty: solid
sources: [sources/2026-11-30-digitalocean-droplets-pricing.md]
links: ["[[2026-11-30-digitalocean-per-second-billing]]", "[[2026-11-30-digitalocean-v5-droplets]]"]
--- 
## Claim
DigitalOcean Marketplace 1-Click Apps charge only for the underlying compute on which the app runs; the app itself is not separately priced.

## Why It Matters
Marketplace 1-Click Apps simplify the deployment of popular software stacks (databases, frameworks, CMS platforms) by bundling the application with the Droplet. Since customers only pay for the underlying compute, there are no unexpected application licensing fees. This makes it easier to predict total costs and compare against self-hosted alternatives. For AI/ML workloads, v5 Droplets with GPU-optimized Marketplace apps provide a streamlined path to deployment without separate GPU marketplace pricing confusion.

## Friction
The "compute only" pricing model means the Marketplace app deployment may include additional resources (storage, networking) that incur extra charges beyond the base Droplet price, which can be confusing for customers who assume the 1-Click price includes everything. This atom does not address whether GPU-optimized Marketplace apps have different pricing structures than CPU-optimized Droplets, which may require separate investigation.