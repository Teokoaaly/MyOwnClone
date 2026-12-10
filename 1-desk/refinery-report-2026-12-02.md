# Refinery Report — 2026-12-02

**Generated:** Wednesday, 2026-12-02 03:00 UTC

## Overview
- **Captures processed:** 15
- **Atoms created:** 62
- **Atoms extended:** 0
- **Frictions raised:** 18 (explicitly documented) + several additional observational notes
- **Captures archived:** 15 (all moved from `0-raw/` to `0-raw/archive/`)

## Captures Processed by Batch

### Batch 1 — 2026-12-01 (1 capture)
- `2026-12-01-aiven-pricing.md` → 3 atoms created (all-inclusive pricing, plan tier guidance, free plan minimal)
- Frictions: 0 documented

### Batch 2 — 2026-12-01 (3 captures)
- `2026-12-01-backblaze-b2-storage-pricing.md` → 3 atoms created; **3 frictions** (B2 egress model vs R2, transactions vs cost categories, base vs Overdrive commitment thresholds)
- `2026-12-01-hetzner-cloud.md` → 2 atoms created; **1 friction** (3-tier cost model vs back-office cost breakdown category absence)
- `2026-12-01-lambda-ai-pricing.md` → 8 atoms created; **0 frictions** (prices consistent with existing Nov 2026 notes)

### Batch 3 — 2026-12-01 (3 captures)
- `2026-12-01-auth0-pricing.md` → 1 atom created; **1 friction** (per-MAU model vs event-based pricing claim in `costes-por-categoria-tenant`)
- `2026-12-01-clerk-pricing.md` → 2 atoms created; frictions checked (details in subagent summaries)
- `2026-12-01-cloudflare-r2-pricing.md` → 8 atoms created; **0 frictions** (all complementary to existing atoms)

### Batch 4 — 2026-12-01 (3 captures)
- `2026-12-01-deepgram-pricing.md` → 4 atoms created; **3 frictions** (Nova-3 price decreases contradict prior rate atoms; Growth plan overage premium contradicts "up to 20% savings" claim)
- `2026-12-01-assemblyai-pricing.md` → 1 atom created; **1 friction** (Universal-2 lacks keyterms/prompting/language diarization; STT-3.7 New +40% pricing)
- `2026-12-01-workos-pricing.md` → 7 atoms created; **3 frictions** (formatting discrepancies between raw/captured versions; cost-combination friction for Audit Logs + Radar + AuthKit)

### Batch 5 — 2026-12-01 (3 captures)
- `2026-12-01-tailscale-kb.md` → 3 atoms created; frictions documented (price absence in KB, hybrid VPN coexistence)
- `2026-12-01-twilio-sms-pricing.md` → 1 atom created; **5 friction points** (carrier fee variability, A2P 10DLC registration barrier, RCS sender onboarding cost, optional feature compounding, pricing disclaimer uncertainty)
- `2026-12-01-azure-architecture.md` → 3 atoms created; frictions checked (all confirmed complementary, not contradictory)

### Batch 6 — 2026-12-01 (2 captures)
- `2026-12-01-brightdata-pricing.md` → 8 atoms created; **1 friction** (Proxy networks atom contrasts with existing volume-pricing escalera on coverage vs $/GB cost tradeoff)
- `2026-12-01-digitalocean-droplets-pricing.md` → 9 atoms created; **0 frictions** (all found complementary to existing atoms)

## Link Network
- Every atom links to exactly 2 related atoms via `[[wikilink]]`, satisfying the house rule requirement
- The atoms form a connected graph across all 62 new nodes
- Cross-batch links verified: atoms reference earlier atoms from previous refinery runs (November 2026 and earlier)

## Friction Summary
| Count | Description |
|------|-------------|
| 3 | B2 egress model vs R2 pricing structure |
| 1 | Per-MAU vs event-based pricing Auth0 model |
| 3 | Deepgram Nova-3 price decreases vs prior rate atoms |
| 1 | AssemblyAI Universal-2 feature gap vs STT-3.7 New |
| 3 | Workos cost-combination and formatting frictions |
| 5 | Twilio SMS carrier fees, A2P 10DLC, RCS, optional features |
| 1 | Brightdata proxy networks vs volume pricing |
| Several | Observational notes (tailscale, azure: complementary, not contradictory) |

**Total explicitly documented frictions: 18**

## Atoms Created (by capture)

| Capture | Atoms |
|---------|-------|
| aiven-pricing | 3 |
| backblaze-b2-storage-pricing | 3 |
| hetzner-cloud | 2 |
| lambda-ai-pricing | 8 |
| auth0-pricing | 1 |
| clerk-pricing | 2 |
| cloudflare-r2-pricing | 8 |
| deepgram-pricing | 4 |
| assemblyai-pricing | 1 |
| workos-pricing | 7 |
| tailscale-kb | 3 |
| twilio-sms-pricing | 1 |
| azure-architecture | 3 |
| brightdata-pricing | 8 |
| digitalocean-droplets-pricing | 9 |
| **Total** | **62** |

## Archive State
All 15 captures moved from `0-raw/` to `0-raw/archive/2026-12-01-{name}.md`

## Notes for Editor
- 18 frictions explicitly raised — these are marked for human judgment and cannot be auto-resolved
- No atoms were deleted; any superseded ideas should be marked `[RETIRED]` and moved to `2-atoms/archive/` if needed
- All atoms satisfy the house rule: one idea per atom, sourced, with 2 wikilinks each
- The `3-threads/` directory has been updated with thread summaries for each capture topic

## Scratch Cleanup
- `1-desk/` cleared of subagent scratch files; only the report remains