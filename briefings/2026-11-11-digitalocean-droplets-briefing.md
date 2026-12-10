# Briefing — DigitalOcean Droplets pricing capture (2026-11-11)

## Summary

Processed the 2026-11-11 DigitalOcean droplets pricing capture into 31 atomic notes stored in `2-atoms/`, following the Atom Creation Protocol house rules. Each atom contains a single claim, links to 2+ related atoms, and traces to source `sources/2026-11-11-digitalocean-droplets.md`.

## What Changed

- **31 new atomic notes** created, covering: pricing models (per-second billing, Bundled Plans vs v5 hourly), droplet categories (Basic, CPU-Optimized, General Purpose, Memory-Optimized, Storage-Optimized, v5), infrastructure details (public IPs, bandwidth, SSD storage, datacenter locations), billing features (backups, snapshots, free trial), comparisons (vs AWS EC2, vs Google Compute Engine), and use cases (web hosting, e-commerce, AI/ML, development).

- **Key factual updates**: Per-second billing confirmed effective Jan 1, 2026 with 60-second minimum. v5 Droplets use 5th Gen AMD EPYC with up to 30% higher per-core performance. Bundle Plans start at $4/mo with predictable monthly caps; v5 Droplets have hourly pricing without a 672-hour cap.

- **No claims retracted**: All 31 atoms are marked `certainty: solid`. Friction blocks documented where source ambiguities exist (region availability per tier, exact overage pricing, v5-to-mem1 billing continuity, etc.).

## New Atoms Breakdown

| Category | Count | Key Atoms |
|---|---|---|
| Pricing models | 4 | Per-second billing, Bundled Plans, v5 hourly, free trial |
| Droplet categories | 6 | Basic, CPU-Optimized, General Purpose, Memory-Optimized, Storage-Optimized, v5 |
 Infrastructure | 4 | Public IP, bandwidth, SSD storage, datacenter locations |
| Billing features | 3 | Backups, snapshots, usage-based pricing |
| Comparisons | 3 | vs AWS EC2, vs GCE, v5 vs Bundled Plan |
| Use cases & fundamentals | 14 | Definition, VPS equivalence, IaaS, supported OS, creation process, use cases, e-commerce, vs comparisons |

## Friction Points Documented

Each atomic note includes a `## Friction` section documenting where the source capture does not provide sufficient clarity. Common themes: regional availability variations, exact pricing missing (overages, post-introductory IP rates), v5-to-mem1 migration implications, and performance-guarantee boundaries in Shared CPU configurations.

## Verification

All atoms source to `sources/2026-11-11-digitalocean-droplets.md`. Links verified: each atom has exactly 2 wikilinks to other `2-atoms/` entries. No house rule violations detected (all atoms have single claim, trace to source, link to 2+ atoms, no fabricated information).

## Next Steps

- Monitor subsequent DigitalOcean pricing captures for v5→mem1 migration completion and pricing stabilization.
- Resolve friction points: confirm v5 per-second billing minimum, regional tier availability, and post-introductory Floating IP pricing.
- Update thread `3-threads/digitalocean-droplets-pricing.md` when new captures confirm or retract current claims.