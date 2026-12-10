---
id: 2026-12-09-lambda-tax-note
type: atom
certainty: solid
sources: [sources/2026-12-09-pricing.md]
links: ["[[2026-12-09-lambda-price-change-nov-2026]]", "[[2026-12-09-lambda-a100-40gb-instance-1x]]"]
---
## Claim
All Lambda AI pricing tables include the footnote "* Plus applicable sales tax/VAT/GST," indicating that listed per-GPU/hr prices do not include government consumption taxes that vary by jurisdiction.

## Why It Matters
The "plus applicable sales tax/VAT/GST" disclaimer means the listed $0.79–$9.86/GPU/hr rates are before tax, and final costs will vary by user location, potentially adding 0–27%+ to the base price. For international users or organizations billing through subsidiaries, the effective hourly cost could be meaningfully higher than the sticker price. This tax disclaimer is consistent across all pricing tiers and instance configurations, making it a universal factor in cost calculations. When budgeting Lambda GPU costs for production workloads, the base hourly rate should be multiplied by (1 + tax_rate) where tax_rate is jurisdiction-dependent, typically 0–10% for most US states but potentially 15–27% for European or other jurisdictions with VAT.

---