---
id: 2026-1202-aiven-extended-storage-scaling
type: atom
certainty: solid
sources: [sources/2026-12-02-aiven-pricing.md]
links: []
---

## Claim

Storage scaling availability progression from no scaling (Free) to dynamic at additional cost (Startup, Business) to included (Premium). Free, Developer, and Hobbyist have fixed storage with no dynamic resizing. Startup and Business offer dynamic disk sizing at additional cost. Premium includes dynamic disk sizing at no extra surcharge. This progression means storage cost complexity is tier-dependent, with lower tiers requiring upfront over-provisioning and higher tiers offering flexibility.

## Why It Matters

For workloads with unpredictable storage growth, the Startup tier ($75/month) is the entry point where dynamic disk sizing becomes available, though at additional cost. Premium includes it without extra charge. This creates a cost planning consideration: below Startup, storage must be provisioned upfront and over-provisioned; from Startup upward, dynamic resizing is possible but incurs incremental cost that should be factored into TCO calculations. The "at an additional cost" language for Startup and Business means budget forecasting must include a contingency for storage growth.

## 2026-12-02 — initial capture

Source: `sources/2026-12-02-aiven-pricing.md`. Storage scaling progression: Free/Developer/Hobbyist = fixed, no dynamic resizing. Startup = dynamic at addl cost. Business = dynamic at addl cost. Premium = included. The tier-dependent availability creates a cost-planning friction: lower tiers require upfront over-provisioning, higher tiers offer flexibility at potentially lower total cost if storage growth is significant.
