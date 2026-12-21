---
id: 2026-12-13-cloudflare-r2-egress-libre
type: atom
certainty: solid
sources: [0-raw/archive/2026-12-13-cloudflare-r2.md]
links: ["[[2026-11-09-r2-sin-coste-de-egress]]", "[[2026-12-08-r2-ia-datasets]]"]
---

## Claim
R2 no cobra por egresos: no te despiertas con una factura enorme de salida de datos overnight. El almacenamiento en R2 está desvinculado del coste de transferencia, por lo que la factura de egresos no escala 1:1 con el crecimiento.

## Why It Matters
Para equipos de IA y ML con presupuestos ajustados, eliminar el coste de transferencia cambia radicalmente la ecuación de viabilidad del proyecto. Combinado con la garantía de cero egresos, los pipelines de ML pueden mover petabytes de datos de training entre R2 y herramientas de compute sin incurrir en costes adicionales de salida. Esto contrasta con S3 donde el egress de datasets de training puede convertirse en el rubro de gasto dominante.

## [FRICTION]
> [[2026-11-09-r2-sin-coste-de-egress]] afirma que "R2 no cobra por egresos: no te despiertas con una factura enorme de salida de datos overnight". Esta nota presiona esa creencia desde el lado del usuario: los pipelines de IA pueden mover datos entre R2 y compute sin costes de egresos. Ambas pueden ser ciertas en sus respectivos contextos: la captura del 2026-11-09 documenta el precio cero de egreso, y la captura del 2026-12-13 refuerza que esta característiva se mantiene consistente a lo largo del tiempo. Ambas afirmaciones son compatibles y se refuerzan mutuamente: la consistencia en el tiempo sugiere que esta no es una promoción temporal sino una característica estable de R2.