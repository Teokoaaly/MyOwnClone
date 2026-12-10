---
id: 2026-12-08-r2-sin-egress
type: atom
certainty: solid
sources: [sources/2026-12-08-cloudflare-r2.md]
links: ["[[2026-12-02-r2-sin-egress-fees]]", "[[2026-12-07-r2-escalada-infinita]]"]
---

## Claim
R2 no cobra por egresos: no te despiertas con una factura enorme de salida de datos overnight. El almacenamiento en R2 está desvinculado del coste de transferencia, por lo que la factura se mantiene predecible independientemente del crecimiento.

## Why It Matters
Al no haber cargos por egress, los equipos pueden almacenar y acceder a grandes volúmenes de datos sin preocuparse por que la factura escala 1:1 con el crecimiento. Esto es especialmente crítico para cargas de trabajo de IA y ML que procesan petabytes de datos de training, donde los costos de transferencia en otros proveedores pueden superar los costos de almacenamiento.

## [FRICTION]
> La captura 2026-12-02-cloudflare-products-r2.md también documenta que R2 no cobra por egress, confirmando consistencia a través del tiempo. Ambas capturas validan que esta es una característica estable del producto y no una promoción temporal.

---