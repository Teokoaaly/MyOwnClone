---
id: 2026-12-07-r2-ia-datasets
type: atom
certainty: solid
sources: [sources/2026-12-07-cloudflare-r2.md]
links: ["[[2026-11-29-r2-ia-sin-transferencia]]", "[[2026-12-05-r2-ia-datasets]]"]
---

## Claim
Almacena AI datasets y artefactos de modelos sin cargos de transferencia: al no haber egresos, los flujos de trabajo de training e inference pueden leer/escribir grandes volúmenes de datos sin que los costes de egress se acumulen y saturen la operación.

## Why It Matters
Para equipos de IA con presupuestos ajustados, eliminar el coste de transferencia cambia radicalmente la ecuación de viabilidad del proyecto. Combinado con la garantía de cero egresos (ver [[2026-11-09-r2-sin-coste-de-egress]]), los pipelines de ML pueden mover petabytes de datos de training entre R2 y herramientas de compute sin incurrir en costes adicionales de salida. Esto contrasta con S3 donde el egress de datasets de training puede convertirse en el rubro de gasto dominante. La API S3-compatible permite usar herramientas existing (boto3, PIL, OpenCV) sin reescribir, y la API nativa de Workers permite procesar datos en el edge sin moverlos fuera de la red Cloudflare.

## [FRICTION]
> [[2026-11-29-r2-ia-sin-transferencia]] documenta el mismo caso de uso de AI datasets sin cargos de transferencia desde una captura anterior. La captura del 2026-12-07 re-observa esta capability, lo que refuerza que R2 mantiene su posición como opción favorable para cargas de trabajo de IA donde el egreso sería el rubro de gasto dominante. Ambas afirmaciones son compatibles y se refuerzan mutuamente: la consistencia en el tiempo sugiere que esta no es una promoción temporal sino una característica estable del producto.

---