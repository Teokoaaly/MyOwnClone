---
id: 2026-12-08-digitalocean-marketplace-apps.md
type: atom
certainty: solid
sources: [sources/2026-12-08-digitalocean-droplets-pricing.md]
links: ["[[2026-12-08-digitalocean-per-second-billing]]", "[[2026-12-08-digitalocean-v5-droplets]]"]
---
## Claim
DigitalOcean Marketplace 1-Click Apps charge you only for the underlying compute on which the app runs. The application software layer is not separately charged.

## Why It Matters
Marketplace 1-Click Apps simplify the deployment of popular software stacks by bundling the application with the compute resource. Customers only pay for the underlying droplet infrastructure, not the application software, reducing complexity and potentially lowering costs compared to manually installing and maintaining the same software on unmanaged droplets.

## [FRICTION>
> [[2026-12-08-digitalocean-per-second-billing]] applies to the underlying compute regardless of whether it's a Marketplace app or a standard droplet. However, the inability to separately cost-optimize the application layer may create friction for users who want to compare the total cost of ownership between Marketplace apps and self-managed installations, since the app cost is hidden within the droplet pricing.