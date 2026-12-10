---
id: 2026-1202-aiven-storage-scaling
type: atom
certainty: solid
sources: [sources/2026-12-02-aiven-pricing.md]
links: []
---

## Claim

Dynamic disk sizing is not available on Free, Developer, or Hobbyist plans. It becomes available at an additional cost from the Startup tier upward: Startup and Business offer dynamic sizing with additional cost, and Premium includes it as part of the plan. This progression means storage scaling cost complexity is entry-barrier dependent.

## Why It Matters

For workloads with unpredictable storage growth, the Startup tier ($75/month) is the entry point where dynamic disk sizing becomes available, though at additional cost. Premium includes it without extra surcharge. This creates a cost planning consideration: below Startup, storage must be provisioned upfront and over-provisioned; from Startup upward, dynamic resizing is possible but incurs incremental cost that should be factored into TCO calculations.

## 2026-12-02 — initial capture

Source: `sources/2026-12-02-aiven-pricing.md`. Storage scaling: Free/Developer/Hobbyist = not available (fixed storage). Startup = available at additional cost. Business = available at additional cost. Premium = included. Dynamic disk sizing availability progression: no scaling → addl cost Startup → addl cost Business → included Premium.
