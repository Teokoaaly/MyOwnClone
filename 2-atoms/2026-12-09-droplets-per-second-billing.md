--- 
id: 2026-12-09-droplets-per-second-billing 
type: atom 
certainty: solid 
sources: [sources/2026-12-09-droplets.md] 
links: ["[[2026-12-09-droplets-basic]]", "[[2026-12-09-droplets-cpu-optimized"]] 
--- 

## Claim
Effective January 1, 2026, DigitalOcean moved to per-second billing (with a minimum charge of 60 seconds or $0.01, whichever is higher) for Droplets, offering truly granular cost control that drastically reduces spending on short-lived workloads like running batch jobs and automated testing.

## Why It Matters
Per-second billing provides cost savings for short-lived and intermittent workloads by charging only for actual compute time used, eliminating the waste of hourly rounding. This model makes Droplets more economical for bursty applications, development, testing, and automated workflows where instances start and stop frequently. However, consistently long-running workloads may still find monthly-capped bundled plans more cost-effective, requiring users to match the billing model to their specific workload patterns.

## Friction
[[2026-12-09-droplets-basic]] monthly-capped bundles abstract cost behind fixed limits, making direct per-second cost comparison difficult for mixed workloads. [[2026-12-09-droplets-v5]] v5 Droplets are billed on actual hours used and are not capped at 672 hours, creating a different cost calculus than bundled per-second models. Users must understand their workload's runtime distribution to choose the optimal billing approach, and the 60-second minimum may still overcharge very fleeting tasks.