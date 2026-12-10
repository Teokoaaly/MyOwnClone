---
id: 2026-1106-workos-annual-credits
type: atom
certainty: solid
sources: [sources/2026-11-06-workos-pricing.md]
links: ["[[2026-1105-workos-la-etiqueta-available-for-all-accounts-sigue-descolocada-en-la-sexta-captura]]", "[[2026-1104-workos-el-render-de-soporte-confirma-que-scale-no-incluye-revision-trimestral]]"]
---
## Claim
**Annual Credits** is WorkOS's growth-focused pricing tier for teams focused on expansion and predictable pricing. It includes everything in **Pay as you go**, plus: pre-pay credit discounts, 99.99% uptime SLA, guided migration and onboarding, and guaranteed support SLA. Annual Credits replace the per-month billing with pre-paid credits, offering cost savings for committed usage.

## Why It Matters
For teams scaling beyond the free tier, Annual Credits provide pricing predictability and cost savings through pre-pay discounts. The 99.99% uptime SLA and guaranteed support response times make it viable for enterprise customers requiring reliability commitments. Guided migration and onboarding reduce the operational overhead of transitioning from self-service to supported usage, which is critical for teams where infrastructure constraints (e.g., ≤€4/month budget) make dedicated ops staff infeasible.

## [FRICTION]

> [[2026-1105-workos-annual-credits-conserva-sus-dos-definiciones-en-la-sexta-captura]] afirma, en su Claim, que Annual Credits incluye "Everything in **Pay as you go**, plus... / Pre-pay credit discounts / **99.99% uptime SLA** / Guided migration and onboarding / Guaranteed support SLA" — sin "Dedicated Slack channel"; y el banner inferior "Annual credits" (líneas 446-460) lista "Everything in **Pay as you go**, plus... / Pre-pay credit discounts / Guided migration and onboarding / Guaranteed support SLA / **Dedicated Slack channel**" — sin SLA de uptime. La tarjeta "## Pay as you go" (líneas 16-31) sigue incluyendo "Dedicated Slack channel" entre sus inclusiones. Es decir: la contradicción interna de la página **queda confirmada en dos capturas crudas consecutivas** (11-05 y 11-06).

> Ambas no pueden ser completamente correctas: o la página mantiene dos definiciones divergentes de Annual Credits (lo que las capturas del 11-04, 11-05 y 11-06 apoyan) o la tabla del 11-01/11-02 era una condensación que fusionó ambas listas. El costo operativo para el vault es directo: **el SLA de uptime del 99,99% es un atributo exclusivo de la tarjeta superior**, y el "canal de Slack dedicado" que el banner atribuye a Annual Credits **ya está en Pay as you go**, de modo que **Annual Credits no se diferencia de Pay as you go por el Slack**. Marcado para juicio humano, no auto-resuelto.

> ---

> **Verificación con captura 11-06**: la tarjeta superior "## Annual Credits" (líneas 35-50) lista "99.99% uptime SLA" (línea 45) y sin "Dedicated Slack channel"; el banner inferior "Annual credits" (líneas 446-460) lista "Dedicated Slack channel" (línea 460) y sin SLA de uptime. Las tres menciones de "Dedicated Slack channel" en la fuente del 11-06 están en líneas 28 (Pay as you go), 460 (Annual credits banner), y la única de "99.99% uptime SLA" está en línea 45 (Annual credits card). Verificado con `grep -n` sobre la fuente.