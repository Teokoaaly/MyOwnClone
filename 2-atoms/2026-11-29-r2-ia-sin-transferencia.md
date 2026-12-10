---
id: 2026-11-29-r2-ia-sin-transferencia
type: atom
certainty: solid
sources: [sources/2026-11-29-cloudflare-r2-storage.md]
links: ["[[2026-11-09-r2-sin-coste-de-egress]]", "[[2026-11-09-r2-api-s3-compatible]]"]
---

## Claim
R2 es adecuado para almacenar AI datasets y artefactos de modelos sin cargos de transferencia: al no haber egresos, los flujos de trabajo de entrenamiento y inference pueden leer/escribir grandes volúmenes de datos sin que los costes de egress se acumulen y saturen la operación.

## Why It Matters
La captura del 2026-11-29 incluye la sección de casos de uso que menciona explícitamente: "Store AI datasets and model artifacts without transfer fees". Combinado con el claim de cero egresos (ver [[2026-11-29-r2-verificacion-no-egreso]]), esto significa que los pipelines de ML pueden mover petabytes de datos de training entre R2 y herramientas de compute sin incurrir en costes adicionales de salida. Esto contrasta con S3 donde el egress de datasets de training puede convertirse en el rubro de gasto dominante. La integración S3-compatible (ver [[2026-11-09-r2-api-s3-compatible]]) permite usar herramientas existing (boto3, PIL, OpenCV) sin reescribir, y la API nativa de Workers permite procesar datos en el edge sin moverlos fuera de la red Cloudflare. Para equipos de IA que operan con presupuestos ajustados, eliminar el coste de transferencia cambia radicalmente la ecuación de viabilidad del proyecto.
