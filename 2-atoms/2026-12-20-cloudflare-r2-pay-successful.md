---
id: 2026-12-20-cloudflare-r2-pay-successful
type: atom
certainty: tentative
sources: [sources/2026-12-20-cloudflare-r2-egress-free-object-storage-4.md]
links: ["[[2026-12-13-cloudflare-r2-precio]]", "[[2026-10-29-workers-ai]]"]
---

## Claim
R2's pricing model is pay-for-what-you-use — you pay only for successful results, not for failed or retried operations.

## Why It Matters
R2's class-based operation pricing (Class A writes/listings, Class B reads) means you only pay for actual API operations executed. Combined with no egress fees, this creates a cost model where failed retries or internal listing operations don't accumulate charges, making it predictable for workloads with variable retry patterns.

## Links
- [[2026-12-13-cloudflare-r2-precio]]: Documents R2's operation-class pricing model ($4.50/M Class A, $0.36/M Class B).
- [[2026-10-29-workers-ai]]: Notes the pay-as-you-go model for Workers AI ($0.011/K neurons after free tier), establishing the parallel pay-for-what-you-use philosophy.