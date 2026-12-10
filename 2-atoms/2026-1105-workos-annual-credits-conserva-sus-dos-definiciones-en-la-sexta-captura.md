---
id: 2026-1105-workos-annual-credits-conserva-sus-dos-definiciones-en-la-sexta-captura
type: atom
certainty: solid
sources: [sources/2026-11-05-workos-pricing.md]
links: ["[[2026-1104-workos-annual-credits-se-describe-de-dos-formas-distintas]]", "[[2026-1031-workos-annual-credits-frente-a-pay-as-you-go]]", "[[2026-1105-workos-sexta-captura-con-cuerpo-byte-identico-a-la-del-11-04]]"]
---

## Claim
La **sexta** captura de `workos.com/pricing` (2026-11-05) **reproduce sin variación las dos definiciones divergentes del plan Annual Credits** ya documentadas en [[2026-1104-workos-annual-credits-se-describe-de-dos-formas-distintas]]: la tarjeta superior "## Annual Credits" (líneas 35-50) lista "Everything in **Pay as you go**, plus... / Pre-pay credit discounts / **99.99% uptime SLA** / Guided migration and onboarding / Guaranteed support SLA" — sin "Dedicated Slack channel"; y el banner inferior "Annual credits" (líneas 446-460) lista "Everything in **Pay as you go**, plus... / Pre-pay credit discounts / Guided migration and onboarding / Guaranteed support SLA / **Dedicated Slack channel**" — sin SLA de uptime. La tarjeta "## Pay as you go" (líneas 16-31) sigue incluyendo "Dedicated Slack channel" entre sus inclusiones. Es decir: la contradicción interna de la página **queda confirmada en dos capturas crudas consecutivas**.

## Why It Matters
Esto convierte una contradicción vista en una sola captura en un **rasgo estable de la página**, no en un artefacto puntual del extractor: si el 11-04 y el 11-05 coinciden byte a byte en las dos listas, la divergencia no puede atribuirse a un fallo de transcripción de un día. La consecuencia para el modelo de costes del vault es directa y no cambia: **el SLA de uptime del 99,99% es un atributo exclusivo de la tarjeta superior**, y el "canal de Slack dedicado" que el banner atribuye a Annual Credits **ya está en Pay as you go**, de modo que **Annual Credits no se diferencia de Pay as you go por el Slack**.

Operativamente, esto deja al vault con una regla de citación y una conclusión de coste: para un SaaS pequeño como el del vault (ver [[2026-1105-workos-sexta-captura-con-cuerpo-byte-identico-a-la-del-11-04]], el cuerpo de la sexta captura es idéntico al de la quinta), el único argumento verificable para pagar un plan enterprise en vez de Pay as you go es el **SLA de uptime del 99,99%** y el **SLA de soporte garantizado**, ambos **sin precio publicado**; el resto de la lista del banner inferior no aporta nada que Pay as you go no dé ya. El precio de Annual Credits sigue sin publicarse, así que la comparación cuantitativa con Auth0 o Clerk sigue incompleta.

## [FRICTION]
> [[2026-1031-workos-annual-credits-frente-a-pay-as-you-go]] afirma, en su Claim, que Annual Credits incluye "**SLA de 99,99% de uptime**, migración y onboarding guiados y **SLA de soporte garantizado** y canal de Slack dedicado", fundiendo en un mismo listado la tarjeta superior y el banner inferior.
> Este átomo presiona esa creencia en dos puntos, ahora con **dos capturas crudas consecutivas** como respaldo: (a) el banner inferior **no** menciona el SLA de uptime del 99,99% —ese atributo solo existe en la tarjeta superior—; y (b) el "canal de Slack dedicado" que el átomo atribuye a Annual Credits aparece en la página como inclusivo **de Pay as you go** y nunca como una ventaja que la página atribuya solo a Annual Credits.
> Ambas no pueden ser completamente correctas: o la página mantiene dos definiciones divergentes de Annual Credits (lo que las capturas del 10-31, 11-04 y 11-05 apoyaban) o la tabla del 11-01/11-02 era una condensación que fusionó ambas listas. Marcado para juicio humano, no auto-resuelto. **El precio de Annual Credits sigue sin publicarse**, así que esa conclusión no se ve afectada.

## Nota de verificación
sources/2026-11-05-workos-pricing.md: tarjeta "## Pay as you go" líneas 16-31 con "- Dedicated Slack channel" (línea 28); tarjeta "## Annual Credits" líneas 35-50 con "- 99.99% uptime SLA" (línea 45) y sin "Dedicated Slack channel"; banner "Annual credits" líneas 446-460 con "- Dedicated Slack channel" (línea 460) y sin SLA de uptime. Verificado con `grep -n` sobre la fuente del 11-05: las tres coincidencias de "Dedicated Slack channel" están en 28 y 460, y la única de "99.99% uptime SLA" en 45.
