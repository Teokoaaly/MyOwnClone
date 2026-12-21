---
id: 2026-12-13-cloudflare-r2-ia-datasets
type: atom
certainty: solid
sources: [0-raw/archive/2026-12-13-cloudflare-r2.md]
links: ["[[2026-12-08-r2-ia-datasets]]", "[[2026-11-09-r2-sin-coste-de-egress]]"]
---

## Claim
R2 es ideal para almacenar datasets y artifacts de IA/ML: se pueden guardar training data, model weights y datasets de analytics accesibles desde cualquier proveedor de compute sin cargos de transferencia.

## Why It Matters
Para equipos de IA con presupuestos ajustados, eliminar el coste de transferencia cambia radicalmente la ecuación de viabilidad del proyecto. Combinado con la garantía de cero egresos, los pipelines de ML pueden mover petabytes de datos de training entre R2 y herramientas de compute sin incurrir en costes adicionales de salida. Esto contrasta con S3 donde el egress de datasets de training puede convertirse en el rubro de gasto dominante. La API S3-compatible significa que los tools y workflows existentes funcionan sin modificación.

## [FRICTION]
> [[2026-12-08-r2-ia-datasets]] documenta el caso de uso de IA datasets en R2, y esta nota extiende el mismo claim desde la captura del 2026-12-13. Ambas pueden ser ciertas: la capacidad de almacenar AI datasets en R2 sin costos de egresos es una feature consistente anunciada y mantenida a lo largo del tiempo. La captura del 2026-12-13 refuerza que R2 mantiene esta posición como opción favorable para cargas de trabajo de IA donde el egreso sería el rubro de gasto dominante. Ambas afirmaciones son compatibles y se refuerzan mutuamente: la consistencia en el tiempo sugiere que esta no es una promoción temporal sino una característica estable de R2 para cargas de trabajo de IA.