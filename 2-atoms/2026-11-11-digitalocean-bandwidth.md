---
id: 2026-11-11-digitalocean-bandwidth
type: atom
certainty: solid
sources: [sources/2026-11-11-digitalocean-droplets.md]
links: ["[[2026-11-11-digitalocean-droplet-definition]]", "[[2026-11-11-digitalocean-iaas]]"]
---

## Claim

Each Droplet includes a generous amount of free outbound data transfer, starting from 500 GiB/month depending on the plan. Inbound bandwidth is always free.

## Why It Matters

Bandwidth costs are often an overlooked component of cloud infrastructure pricing. The 500 GiB/month minimum inclusion means even the most basic Droplet plans provide substantial outbound data capacity for typical web traffic and API responses. Inbound being always free incentivizes public-facing services without penalty for request volume. For high-traffic workloads, understanding whether a given plan's bandwidth allowance is sufficient — or whether overages are charged at what rate — is critical for accurate cost projection.

## Friction

> The capture states bandwidth starts "from 500 GiB/month" but does not provide a clear scale — whether larger plans include proportionally more bandwidth, whether there are tiers, or whether there's a cap beyond which overage charges apply. The pricing table includes transfer amounts per plan (500 GiB, 1 TiB, 2 TiB, etc.), but the relationship between plan size and included bandwidth is not explicitly stated as a formula or scale. Overage pricing, if it exists, is not mentioned in the source.

---