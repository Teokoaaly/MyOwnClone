---
id: 2026-12-01-backblaze-b2-10gb-gratis
type: atom
certainty: solid
sources: [sources/2026-12-01-backblaze-b2-storage-pricing.md]
links: ["[[2026-11-30-backblaze-b2-precio-base]]", "[[2026-1031-r2-egress-cero-contrasta-con-egress-de-workers]]"]
---

## Claim

Backblaze B2 offers the first 10GB of storage free every month with no minimum file size or storage duration fees attached.

## Why It Matters

This free tier lowers the barrier to entry for individuals and small projects, allowing them to start storing data without cost. Combined with the "3x free egress" policy (ver [[2026-1102-backblaze-b2-egreso-gratis-ilimitado-via-cdn-y-partners]]), the effective cost of getting data in and out for small workloads can be zero. R2 (Cloudflare) also offers a free tier but at $0.015/GB/month after the first 10 GB-month, making B2's flat free tier more predictable for very small workloads.

## [FRICTION]

> [[2026-1031-r2-egress-cero-contrasta-con-egress-de-workers]] afirma que R2 no cobra por egresos nada más, mientras que este átomo docena que B2 cobra $0.01/GB después de los primeros 3x de almacenamiento medio. Ambas pueden ser correctas simultáneamente: R2 elimina el coste de egreso por completo, pero B2 tiene un umbral de 3× almacenamiento medio gratis antes de cobrar. No se puede resolver automáticamente qué modelo es mejor para un caso de uso dado; juicio humano necesario.

---