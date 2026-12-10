---
id: 2026-12-05-backblaze-b2-precio-base
type: atom
certainty: solid
sources: [sources/2026-12-05-backblaze-cloud-storage-pricing.md]
links: ["[[2026-11-30-backblaze-b2-precio-base]]", "[[2026-12-04-backblaze-b2-comparacion-egress-y-costos]]"]
---

## Claim

Backblaze B2 Always-Hot Cloud Storage starts at $6.95/TB/mo, billed monthly based on the amount of data stored per byte-hour over the last month at a rate of $6.95/TB/30-days. The pricing is pay-as-you-go with no minimum file size or storage duration fees. The first 10GB of storage is always free.

## Why It Matters

This is the baseline pricing unit for Backblaze B2 object storage. At ~$0.0068/GB/month, B2 is significantly cheaper than R2's ~$0.015/GB/month for stored data, making it the dominant cost factor for long-term backup and archival workloads where storage volume dominates the budget. The generous free tier (10GB storage + 3x egress) eliminates upfront costs for individual developers and small teams. Compared to AWS S3, B2 is modeled approximately 53% lower in cost for comparable workloads (~$1,738 vs $1,964 monthly), with B2 including 750 TB of monthly egress free in the default scenario.

## [FRICTION]

> [[2026-11-30-backblaze-b2-precio-base]] also establishes the $6.95/TB/mo baseline, but this 2026-12-05 capture re-validates the rate as stable across six consecutive captures. The 3x free egress threshold, calculated over monthly byte-hours, creates a practical forecasting challenge: workloads with growth trends, seasonal patterns, or variable egress may exceed the threshold unknowingly, converting what was advertised as "free" egress into $0.01/GB overage charges. Additionally, the comparison example's 53% savings assumes a specific line-item mix ($1,738 vs $1,964); real-world savings will depend on which individual AWS/GCP/Azure services are in use, and many workloads rely on services that have no direct B2 equivalent, requiring a hybrid approach that may dilute the pure B2 price advantage.