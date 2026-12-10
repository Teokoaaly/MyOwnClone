---
id: 2026-1202-aiven-friction-dynamic-storage-cost
type: atom
certainty: solid
sources: [sources/2026-12-02-aiven-pricing.md]
links: []
---

## Claim

Dynamic disk sizing is available only from the Startup tier upward, adding cost complexity for workloads with unpredictable storage growth. Below Startup, storage must be provisioned upfront and over-provisioned, since dynamic resizing is not available. From Startup and Business, dynamic sizing is available but at additional cost. Premium includes dynamic sizing without extra surcharge.

## Friction

The cost of dynamic storage is not transparently priced on the public pricing page, creating uncertainty for budget planning. Workloads that start on Free/Developer/Hobbyist and later need dynamic scaling must plan a tier migration, incurring both operational overhead and potential cost changes. The "at an additional cost" language without specific pricing makes it difficult to forecast TCO for growing workloads.

## 2026-12-02 — initial capture

Source: `sources/2026-12-02-aiven-pricing.md`. Dynamic disk sizing: not available on Free/Developer/Hobbyist; available at additional cost on Startup and Business; included on Premium. The lack of transparent pricing for the addl cost creates budget planning friction for growing workloads.
