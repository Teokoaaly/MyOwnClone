---
id: 2026-1107-r2-escalada-infinita
type: atom
certainty: solid
sources: [sources/2026-11-07-cloudflare-r2-storage.md]
links: ["[[2026-1031-r2-egress-cero-contrasta-con-egress-de-workers]]", "[[2026-10-29-r2-storage]]"]
---

## Claim
Cloudflare R2 ofrece escala near-infinite: se pueden crear millones de buckets y acceder a los datos desde cualquier lugar, escribiendo la cantidad de datos necesaria para ejecutar un negocio sin preocuparse por los límites de almacenamiento.

## Why It Matters
Para aplicaciones que crecen rápidamente o que manejan cantidades variables de datos, R2 elimina la necesidad de planificar capacidad con anticipación. Combinado con la garantía de que "R2 no cobra por egreso" (ver [[2026-1031-r2-egress-cero-contrasta-con-egress-de-workers]]), el coste de almacenamiento se vuelve predecible y fijo ($0.015/GB-month después de los primeros 10 GB-month gratis), lo que permite a los proyectos escalar sin que la factura de storage crezca descontroladamente.