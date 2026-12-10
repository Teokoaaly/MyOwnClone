---
id: 2026-1208-hetzner-cloud
type: atom
certainty: solid
sources: [sources/2026-12-08-hetzner-cloud.md]
links: ["[[2026-1109-hetzner-general-purpose-dedicated]]", "[[2026-1031-hetzner-cloud]]"]
---

## Claim
Hetzner Cloud offers three pricing tiers as of the 2026-12-08 capture: Cost-Optimized starting from €5.99/mo ex-VAT (1 vCPU AMD, 2 GB RAM, 20 TB included traffic), Regular Performance starting from €5.49/mo ex-VAT (1 vCPU AMD, 2 GB RAM), and Dedicated General Purpose starting from €36.99/mo ex-VAT (dedicated vCPUs, high CPU usage, high-traffic applications). All tiers include 20 TB monthly traffic with €1.00/TB overage in the EU, stateful firewalls, IPv4 primary €0.00, and API/CLI access. The page differentiates shared (variable usage, development/testing) from dedicated (sustained high workloads, production) resources.

## Why It Matters
This capture establishes the baseline infrastructure cost for Hetzner Cloud VMs in the €5-37/mo range, which is competitive against per-seat SaaS cost models documented in `costes-por-categoria-tenant`. The traffic cost savings versus hyperscalers (Hetzner €0.00/mo vs AWS €1,612.01, Azure €1,329.68, Google €1,370.49 for 20 TB) remain a key differentiator for cost-sensitive workloads. The pricing structure is consistent with the 2026-12-03 capture, confirming stability in the entry-level and mid-tier plans. However, the €36.99 entry price for Dedicated General Purpose contradicts the €43.49 baseline established by seven consecutive captures in `2026-1109-hetzner-general-purpose-dedicated.md`, maintaining friction around whether the price has decreased or the widget display reflects a different configuration.

## [FRICTION]
> [[2026-1109-hetzner-general-purpose-dedicated]] afirma que los planes General Purpose con recursos dedicados comienzan en **€43,49/mes ex-VAT**, consolidado en siete capturas consecutivas desde el 22-10. Esta captura del 2026-12-08 muestra **€36,99/mes ex-VAT** para la familia General Purpose. Ambas no pueden ser completamente correctas. Posibles explicaciones: (1) el widget de la página cambió el formato de visualización o incluyó ofertas temporales; (2) el precio realmente disminuyó entre capturas y el átomo precedente no fue actualizado; (3) hay configuraciones de plan diferentes no diferenciadas en la captura de widget. Marcado para juicio humano, no auto-resuelto.

## Nota de verificación 2026-12-08
La calculadora de la página renderiza tres familias con precios de entrada: Cost-Optimized €5.99/mo, Regular Performance €5.49/mo, y Dedicated General Purpose €36.99/mo (todos ex-VAT). El tráfico incluido es 20 TB en todos los casos con €1.00/TB sobre el límite en EU. Las certificaciones (GDPR, ISO/IEC 27001, SLA 99.9%) y la procedencia Alemania/Finlandia se mantienen idénticas a capturas previas. El comparador de tráfico muestra Hetzner €0.00/mo contra AWS €1,612.01, Azure €1,329.68, Google €1,370.49/mo. La captura confirma la consistencia de los precios de entrada entre el 03-12 y el 08-12, validando que no ha habido cambio en la estructura de precios durante este periodo.