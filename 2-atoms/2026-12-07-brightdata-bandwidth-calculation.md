---
id: 2026-12-07-brightdata-bandwidth-calculation
type: atom
certainty: solid
sources: [sources/2026-12-07-brightdata-pricing.md]
links: ["[[2026-12-07-brightdata-daily-usage-limits]]", "[[2026-12-07-brightdata-pay-as-you-go]]"]
---

## Claim
Bright Data calculates **bandwidth** as the sum of data transmitted to and from the target site: **request headers + request data (POST) + response headers + response data**. Traffic used during the trial period is listed on the dashboard but is not counted toward the bill.

## Why It Matters
Bandwidth calculation methodology affects cost predictability. Since both upload and download data are counted, the total billed bandwidth can be higher than the raw response size alone. POST request data and headers are included, which means API calls with large payloads or many headers contribute to usage. Understanding what is included helps customers estimate costs more accurately and decide whether the pay‑as‑you‑go or monthly commitment plan is more cost‑effective for their workload.

## [FRICTION]
>[[2026-12-07-brightdata-pay-as-you-go]] states a rate of $4.00/GB (50% off → $2.00/GB) for the PAYG plan, but does not define whether "GB" refers to the bandwidth calculation method described in this atom (request+response full duplex) or a downstream‑only measure. If the rate applies to full‑duplex summed data, costs could be double what a downstream‑only interpretation would suggest. The pricing page does not clarify the directionality of the GB unit, creating a potential misunderstanding that is marked for human judgment.