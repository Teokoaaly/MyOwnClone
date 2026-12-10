CAPTURE: Processed capture 0-raw/2026-11-30-digitalocean-droplets.md → source sources/2026-11-30-digitalocean-droplets-pricing.md (DigitalOcean Droplets pricing page, captured 2026-11-30). Extracted 13 distinct claims/insights/facts from the source.

ATOMS_CREATED (13):
- 2026-11-30-digitalocean-per-second-billing: Per-second billing effective Jan 1, 2026 (60s minimum/$0.01); links to basic + cpu-optimized
- 2026-11-30-digitalocean-basic-droplets: Most efficient CPU at lower cost; ideal for bursty apps; links to per-second + cpu-optimized
- 2026-11-30-digitalocean-cpu-optimized-droplets: 2:1 memory-to-CPU ratio; media streaming/gaming/analytics; Premium adds 10Gbps/NVMe; links to per-second + general-purpose
- 2026-11-30-digitalocean-general-purpose-droplets: Balanced memory-to-CPU ratio; production workloads; Premium adds 10Gbps/NVMe; links to per-second + cpu-optimized
- 2026-11-30-digitalocean-memory-optimized-droplets: 8 GiB RAM per vCPU; avoids swapping/OOM; NVMe SSDs; links to per-second + storage-optimized
- 2026-11-30-digitalocean-storage-optimized-droplets: NVMe SSDs; order-of-magnitude faster disk; I/O-intensive workloads; links to per-second + memory-optimized
- 2026-11-30-digitalocean-v5-droplets: 5th Gen AMD EPYC; video transcoding/AI/ML/high-traffic; Shared vs General Purpose variants; links to per-second + cpu-optimized
- 2026-11-30-digitalocean-refund-policy: No refunds; contact support for extenuating circumstances; links to per-second + free-credit
- 2026-11-30-digitalocean-free-credit: $5 credit; utilization-based; 90-day expiration; links to per-second + refund-policy
- 2026-11-30-digitalocean-billing-alerts: Email alerts when monthly spending exceeds threshold; budget management; links to per-second + refund-policy
- 2026-11-30-digitalocean-marketplace-apps: 1-Click Apps charge only underlying compute; no separate app licensing; links to per-second + v5-droplets
- 2026-11-30-digitalocean-payment-removal: Cannot remove default payment method; other methods deletable; links to refund-policy + free-credit
- 2026-11-30-digitalocean-prepayment: Prepayment via sales team only; not self-service; tentative certainty; links to per-second + v5-droplets

ATOMS_EXTENDED: None. All 13 atoms are newly created for the 2026-11-30 capture date. Existing atoms in 2-atoms/ covered similar topics from earlier dates (Oct-Nov 2026), but the 2026-11-30 capture warranted new atoms with the current capture date.

FRICTIONS_RAISED (13 friction points across atoms):
- Per-second: 60s minimum nullifies granularity for <60s workloads
- Basic Droplets: May not satisfy sustained-load workloads needing guaranteed CPU
- CPU-Optimized: 2:1 ratio may overprovision memory; Premium premium may not be justified
- General Purpose: Balanced ratio may not be optimal for any specific workload class
- Memory-Optimized: 8 GiB/vCPU may be insufficient for high memory-to-CPU ratios; premium pricing
- Storage-Optimized: Extreme I/O focus limits memory capacity; premium pricing for modest I/O needs
- v5 Droplets: Shared variant may not suit consistent-performance workloads; AMD compatibility for ML frameworks
- Refund Policy: Absolute no-refund policy raises barrier for new customers; no risk mitigation
- Free Credit: 90-day expiration may penalize inactive accounts; utilization model can be confusing
- Billing Alerts: Proactive threshold-setting required; email may not integrate with all monitoring tools
- Marketplace Apps: "Compute only" may omit storage/networking extras from base price; GPU pricing ambiguity
- Payment Removal: Cannot clean up payment methods; conflicts with org policies for minimizing stored data
- Prepayment: Sales-mediated process creates high barrier; no published discount tiers; smaller customers excluded

ERRORS: None. All 13 atoms written with valid YAML frontmatter (id, type, certainty, sources, links), ## Claim, ## Why It Matters, and ## Friction sections. Each atom links to at least 2 related atoms via wikilinks. Total: 13 atoms, 182 lines across all files.