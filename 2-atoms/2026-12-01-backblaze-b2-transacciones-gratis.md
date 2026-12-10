---
id: 2026-12-01-backblaze-b2-transacciones-gratis
type: atom
certainty: solid
sources: [sources/2026-12-01-backblaze-b2-storage-pricing.md]
links: ["[[2026-11-30-backblaze-b2-precio-base]]", "[[2026-1102-backblaze-b2-egreso-gratis-ilimitado-via-cdn-y-partners]]"]
---

## Claim

Backblaze B2 provides free API calls (Class A, B, and C are free for pay-as-you-go customers; the first 2,500 Class D calls per day are free) and charges no minimum file size or storage duration fees, enabling true pay-as-you-go object storage.

## Why It Matters

The absence of minimum file size fees means B2 is viable for backup workloads consisting of many small files, where other providers charge per-file minima. Free API calls up to Class C remove cost friction for metadata operations. Beyond the free allowance, Class D transactions cost $0.004 per 10,000 calls, which is negligible for most applications but important to track at extreme scale.

## [FRICTION]

> [[2026-1102-backblaze-b2-egreso-gratis-ilimitado-via-cdn-y-partners]] documenta que el egreso (salida de datos) tiene costos después de 3× almacenamiento medio, mientras que este átomo se centra en los costes de entrada (transacciones/API). No hay contradicción directa: ambos son categorías facturables distintas, pero el usuario que no controle ambos puede sorprenderse cuando la factura de egreso aparece aparte de la de almacenamiento. Marcado para juicio humano: lleva la contabilidad de ambas categorías por separado.