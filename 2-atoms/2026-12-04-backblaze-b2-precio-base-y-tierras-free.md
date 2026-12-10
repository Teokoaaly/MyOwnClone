---
id: 2026-12-04-backblaze-b2-precio-base-y-tierras-free
type: atom
certainty: solid
sources: [sources/2026-12-04-backblaze-b2-storage-pricing.md]
links: ["[[2026-11-30-backblaze-b2-precio-base]]", "[[2026-12-03-backblaze-b2-10gb-gratis]]"]
---

## Claim

Backblaze B2 Cloud Storage starts at $6.95/TB/month, billed monthly based on byte-hour storage rates. The first 10GB of storage is always free with no conditions or time limits. Free egress up to 3x the average monthly data stored is included; Class D transactions cost $0.004 per 10,000 calls (first 2,500 calls per day are free). No minimum file size or storage duration fees apply.

## Why It Matters

The baseline $6.95/TB/mo rate makes B2 significantly cheaper than competing object stores (~$0.0068/GB/month vs ~$0.015/GB/month for R2), positioning it as the dominant cost factor for long-term backup and archival workloads where storage volume dominates the budget. The generous free tier (10GB storage + 3x egress) eliminates upfront costs for individual developers and small teams, lowering the barrier to entry for new projects. Combined with free API calls (Class A, B, C) and no minimum storage duration, B2 is viable for workloads ranging from personal archives to production applications without requiring committed spending.

## [FRICTION]

The 3x free egress threshold, while generous, creates a moving target — the monthly average is calculated over byte-hours over the billing cycle, so workloads with seasonal growth, promotional bursts, or sustained high throughput may unexpectedly exceed the threshold and incur $0.01/GB overage charges. Teams must monitor storage byte-hours regularly to avoid surprise costs. This friction is partially mitigated by B2 Overdrive's unlimited free egress, but at $15/TB/mo the cost differential vs the base tier is substantial, requiring intentional trade-offs between throughput needs and budget predictability.
