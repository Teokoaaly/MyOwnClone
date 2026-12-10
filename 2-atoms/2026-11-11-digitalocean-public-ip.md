---
id: 2026-11-11-digitalocean-public-ip
type: atom
certainty: solid
sources: [sources/2026-11-11-digitalocean-droplets.md]
links: ["[[2026-11-11-digitalocean-droplet-definition]]", "[[2026-11-11-digitalocean-iaas]]"]
---

## Claim

By default, each Droplet comes with its own public IPv4 address. You can also assign Floating IPs to your Droplets for high availability. For Bundled Plans, a public IPv4 is included at no extra cost. Public IPv4 addresses for Droplets with v5 configurations are billed separately from the v5 configuration and appear as their own line item on your invoice.

## Why It Matters

Public IP addressing is fundamental to making Droplets accessible from the internet. The default public IPv4 simplifies initial deployment, while Floating IPs provide high availability failover capabilities — if one Droplet fails, its Floating IP can be reassigned to another. The v5 separate billing for public IPs represents a pricing model change from earlier generations where IPs were typically included, affecting the total cost of ownership for v5-based architectures.

## Friction

> The capture states v5 public IPs are "billed separately" but does not specify the per-hour or per-month rate, only noting the introductory price is "$0.00/hour" subject to change. This lack of transparent pricing makes total cost estimation for v5 deployments with multiple IPs (common in high-availability setups) speculative until the live console displays current rates. Additionally, the distinction between bundled plan IPv4 (included) and v5 IPv4 (separately billed) is not clearly differentiated in terms of which v5 configurations include IPs and which do not.

---