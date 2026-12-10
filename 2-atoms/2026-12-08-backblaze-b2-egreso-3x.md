---
id: 2026-12-08-backblaze-b2-egreso-3x
type: atom
certainty: solid
sources: [sources/2026-12-08-backblaze-cloud-storage-pricing.md]
links: ["[[2026-12-08-backblaze-b2-overdrive]]", "[[2026-12-08-backblaze-b2-transacciones]]"]
---

## Claim

Backblaze B2 da "**Free egress up to 3x storage**": "All B2 Cloud Storage users get free egress up to 3x their average monthly storage… Egress beyond 3x is just **$0.01/GB**", con el promedio mensual calculado sobre byte-horas del ciclo de facturación; el pie del calculador lo repite: "*Up to 3x of average monthly data stored, then $0.01/GB for additional egress*".

## Why It Matters

Es el punto exacto donde B2 y R2 se separan: el modelo de coste de R2 documentado en [[2026-1031-cloudflare-r2-storage]] es "costo total = GB × $0.015, **independientemente del volumen de lectura**", mientras que B2 acota el egreso gratuito a 3× el almacenamiento medio y luego cobra $0.01/GB. Para un backup de Postgres el patrón de uso es asimétrico y favorable a B2: se escriben muchos snapshots (barato, sin coste de egreso) y se restaura pocas veces, así que la allowance gratuita (3×) cubre las restauraciones con holgura; el riesgo real es el **inverse**: restaurar masivamente un backup (p. ej. disaster recovery completo de 1 TB) cuesta 1 TB × $0.01 = ~$10 en egreso, y ese coste no existe en R2. El umbral de decisión no es "B2 o R2" sino "cuántas restauraciones completas al mes toleramos pagar". También es el punto donde el eje abierto del vault —[[2026-1022-costes-por-categoria-tenant]]— se juega en la práctica: el egreso es una categoría de coste de plataforma (categoryPlatformOps) que hoy no aparece en el corte.

## [FRICTION]

> [[2026-1031-cloudflare-r2-storage]] afirma que R2 es un "pure capacity-cost model where cost scales with stored data volume rather than number of users", pero añade que su coste por GB de egreso es $0.015 "independientemente del volumen de lectura". B2's 3× free egress model **no es** un pure capacity model: hay un componente de egreso libre hasta un umbral y otro de sobrecarga después. Ambas no pueden ser completamente correctas a la vez para casos de uso con patrones de egress variables: el modelo de R2 cobra constantemente $0.015/GB por egress, mientras que B2 lo cobra solo cuando el egress supera 3× el almacenamiento medio. El coste de B2 sigue sin depender del número de asientos —eso no se contradice— pero **no es una función de la capacidad almacenada solamente**: hay un componente de egreso y otro de operaciones. Marcado para juicio humano, no auto-resuelto.

## 2026-12-08 — captura actualizada

La regla 3× / $0.01 por GB se re-verifica **sin cambios** en la captura del 2026-12-08: la ficha de B2 mantiene "Free egress up to 3x storage", el pie del calculador mantiene "*Up to 3x of average monthly data stored, then **$0.01/GB** for additional egress\" y la FAQ mantiene "All B2 Cloud Storage users get free egress up to 3x their average monthly storage… Egress beyond 3x is just **$0.01/GB**—no surprise fees, no penalties". El promedio sigue calculándose sobre byte-horas del ciclo de facturación. La viñeta explicativa "Egress above 3x monthly average storage is also free through many CDN and compute partners; otherwise, overage is billed at $0.01 per GB" también aparece en esta captura completa, a diferencia de algunas capturas parciales anteriores.