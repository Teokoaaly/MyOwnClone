---
id: 2026-11-11-digitalocean-pricing-tiers
type: atom
certainty: solid
sources: [sources/2026-11-11-digitalocean-droplets.md]
links: ["[[2026-11-11-digitalocean-per-second-billing]]", "[[2026-11-11-digitalocean-droplet-definition]]"]
---

## Claim

Bundled Plans start from as low as $4 per month with pricing based on the amount of RAM, CPU, SSD storage, and bandwidth included. v5 Droplets are priced hourly based on the resources you configure, with no 672-hour monthly cap — you pay for actual hours used each month.

## Why It Matters

This pricing distinction represents two fundamentally different models. Bundled Plans offer cost predictability with a monthly cap — you'll never pay more than the flat monthly price. v5 Droplets offer granular, pay-per-use pricing without a hour cap, meaning workloads running more than ~672 hours/month (28 days) could cost more than a Bundled Plan equivalent, while shorter workloads benefit from hourly precision. The choice between models affects not just cost but operational approach: Bundled Plans encourage right-sized static allocations, while v5 Droplets support dynamic, variable workloads.

## Friction

> The capture does not specify the exact threshold at which v5 Droplet costs exceed Bundled Plan equivalents for comparable resources. The "no 672-hour cap" for v5 means extended usage could become expensive, but the capture provides no comparison point or calculator. Additionally, the hourly rate display in the control panel (mentioned for v5) is not described in detail — whether rates update in real-time, have incremental billing increments smaller than an hour, or how the per-second billing from January 1, 2026 interacts with v5's hourly model is unclear.

---