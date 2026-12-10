---
id: 2026-1106-lambda-impuestos-vat-gst
type: pricing-claim
certainty: high
sources: [sources/2026-11-06-lambda-pricing.md]
links: ["[[2026-1101-lambda-presupuesto-4-euros-ordena-de-magnitud-gpu]]", "[[2026-1105-lambda-el-alza-no-alcanza-a-las-filas-de-consumo-de-menos-de-2-29]]"]
---
## Claim
Lambda lists all instance and cluster prices with the disclaimer \"plus applicable sales tax/VAT/GST,\" meaning the per-GPU-hour rates are base amounts before regional tax addition.

## Why It Matters
Tax adds an unpredictable floor to actual spend. The vault's per-GPU-hour budgeting assumes the listed rate is total cost; in reality users in VAT-registered jurisdictions will pay 10-25 % more, which breaks simple hour-based cost projections.

[[2026-1101-lambda-presupuesto-4-euros-ordena-de-magnitud-gpu]] establishes that GPU cloud is two orders of magnitude above the ≤ €4/month budget ceiling; tax could push actual costs further above that threshold. [[2026-1105-lambda-el-alza-no-alcanza-a-las-filas-de-consumo-de-menos-de-2-29]] confirms the floor (Quadro RTX 6000 at $0.69) remains unchanged by tax.