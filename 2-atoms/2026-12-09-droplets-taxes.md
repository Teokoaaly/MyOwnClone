--- 
id: 2026-12-09-droplets-taxes 
type: atom 
certainty: solid 
sources: [sources/2026-12-09-droplets.md] 
links: ["[[2026-12-09-droplets-basic]]", "[[2026-12-09-droplets-per-second-billing"]] 
--- 

## Claim
DigitalOcean is required by law to apply taxes in some countries. Tax inclusion depends on the user's country, and tax rates vary by jurisdiction. Users can learn whether taxes apply to their country, what the tax rate is, and other details through DigitalOcean's tax documentation.

## Why It Matters
Taxes add an additional cost line item to the monthly invoice for users in jurisdictions where DigitalOcean is required to collect taxes. Being aware of tax obligations helps users accurately budget for their Droplet costs and avoids surprise invoice amounts. The tax documentation provides jurisdiction-specific rates and rules, which is particularly important for international users and businesses with tax compliance requirements.

## Friction
[[2026-12-09-droplets-per-second-billing]] per-second billing with taxes calculated on the subtotal can create complex per-second tax calculations that are not transparently shown in the Control Panel preview, potentially leading to underestimation of total cost of ownership. [[2026-12-09-droplets-marketplace-apps]] 1-Click Apps may have different tax treatment than base Droplet compute, and users deploying apps through the Marketplace must verify whether app-associated compute is taxed the same as base Droplet resources.