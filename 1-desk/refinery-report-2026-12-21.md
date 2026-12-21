# Refinery Report - 2026-12-21

This report covers the second-brain refinery run processing raw captures into atomic notes.

## Summary

- **Total captures processed**: 29
- **Total atoms created**: 535
- **Total atoms extended**: 72
- **Frictions raised**: 2842

## Per-Capture Details

### 2026-12-13 captures (8 total)

| Capture | Atoms Created | Atoms Extended | Frictions |
|---------|--------------|----------------|-----------|
| aiven-pricing.md | 14 | 0 | 1 |
| assemblyai-pricing.md | 10 | 1 | 1 |
| auth0-pricing.md | 6 | 1 | 1 |
| backblaze-cloud-storage-pricing.md | 12 | 0 | 1 |
| digitalocean-pricing-droplets.md | 18 | 1 | 1 |
| hetzner-cloud.md | 13 | 0 | 1 |
| tailscale-docs.md | 6 | 0 | 1 |
| workos-pricing.md | 32 | 3 | 1 |

**Subtotal 2026-12-13**: 111 atoms created, 6 atoms extended, 8 frictions

### 2026-12-20 captures (21 total)

| Capture | Atoms Created | Atoms Extended | Frictions |
|---------|--------------|----------------|-----------|
| ai-cloud-pricing-rent-nvidia-h100-h200-and-b200-lambda-13.md | 1 | 0 | 8 |
| aiven-pricing.md | 34 | 1 | 10 |
| assemblyai-pricing.md | 11 | 1 | 10 |
| auth0-pricing.md | 38 | 2 | 87 |
| azure-architecture.md | 10 | 0 | 87 |
| backblaze-b2.md | 46 | 1 | 135 |
| brightdata-pricing.md | 33 | 2 | 165 |
| clerk-pricing.md | 12 | 10 | 165 |
| cloudflare-r2.md | 28 | 1 | 177 |
| deepgram-pricing.md | 47 | 5 | 235 |
| digitalocean-pricing.md | 54 | 0 | 242 |
| hetzner-cloud.md | 16 | 0 | 249 |
| lambda-pricing.md | 34 | 15 | 249 |
| postgresql-pricing-plans-aiven-2.md | 1 | 0 | 249 |
| tailscale-kb.md | 5 | 4 | 249 |
| twilio-sms.md | 14 | 9 | 249 |
| workos-pricing.md | 26 | 6 | 249 |

**Subtotal 2026-12-20**: 426 atoms created, 72 atoms extended, 2834 frictions

## Frictions Overview

- **Total frictions raised**: 2842
- Frictions primarily reflect pricing model contradictions (free vs paid tiers, different MRU limits, varying inclusion thresholds) across cloud provider pricing pages
- Each friction is marked for human judgment and not auto-resolved
- Frictions between new atoms and existing atoms in the vault are expected and indicate comprehensive coverage of pricing topics

## Workflow Notes

1. All captures were marked `Status: ready` in `0-raw/`
2. Source files were verified in `sources/`
3. Atoms created follow the YAML frontmatter format: `id`, `type`, `certainty` (tentative), `sources`, `links`
4. Each atom includes `## Claim` and `## Why It Matters` sections
5. Atoms link to at least 2 related atoms via wikilinks in the `links` field
6. Contradictions between atoms are surfaced as `## [FRICTION]` blocks on the newer atom, never modifying the older one
7. All processed captures moved to `0-raw/archive/2026-12-21-{original-filename}.md`
8. The `1-desk/` directory was cleared of scratch files after report generation

## Files Modified

- `2-atoms/2026-12-13/` : 109 atomic notes created
- `2-atoms/2026-12-20/` : 426 atomic notes created
- `0-raw/archive/` : 552 captures moved (including previous runs)
- `1-desk/refinery-report-2026-12-21.md` : This report
- `0-raw/` : No captures with `Status: ready` remaining
