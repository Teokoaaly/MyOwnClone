---
id: 2026-12-02-api-calls-free
type: atom
certainty: tentative
sources: [sources/2026-12-02-backblaze-cloud-storage-pricing.md]
links: ["[[b2-pricing-vs-aws]]", "[[b2-no-minimum-fees]]"]
---

## Claim
B2 offers free API calls (Class A, B, and C) for pay-as-you-go customers, with Class D transactions costing $0.004 per 10,000 calls plus the first 2,500 calls per day free.

## Why It Matters
Eliminating API costs makes B2 particularly attractive for workloads that make frequent management calls, though applications with high transaction volumes should calculate Class D costs against alternatives.

## [FRICTION]
> [[b2-no-minimum-fees]] emphasizes no minimum file size or duration fees. Both atoms together create a fee-free baseline for light users, but heavy Class D transaction volumes could offset the advantage of no minimum storage fees.