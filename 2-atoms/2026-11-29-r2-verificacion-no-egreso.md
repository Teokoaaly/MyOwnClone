---
id: 2026-11-29-r2-verificacion-no-egreso
type: atom
certainty: solid
sources: [sources/2026-11-29-cloudflare-r2-storage.md]
links: ["[[2026-11-09-r2-sin-coste-de-egress]]", "[[2026-11-10-backblaze-b2-vs-aws-s3-53-ahorro]]"]
---

## Claim
R2 no cobra por egresos: la captura del 2026-11-29 reafirma el modelo de "object storage without egress fees" visto por quinta vez consecutiva desde el 2026-11-02. La factura no escala 1:1 con el crecimiento de datos, ya que el almacenamiento en R2 está desvinculado del coste de transferencia.

## Why It Matters
Esta recaptura del 2026-11-29 confirma la estabilidad del modelo de precios de R2: cinco capturas consecutivas (11-02, 11-03, 11-04, 11-05, 11-06, 11-07, y ahora 11-29) renderizan la misma tabla de precios y el mismo titular de cero coste de egreso. Esto sugiere que no es una promoción temporal sino el modelo estable. Para cargas de trabajo intensivas en datos (AI training data, logs, columnar data), la ausencia de cargo de egreso es el factor que más diferencia a R2 de S3, donde el egreso puede superar el coste de almacenamiento en pocos meses. Backblaze B2 ofrece "free egress up to 3x storage" y luego cobra $0.01/GB adicional, situando a R2 en una posición aún más ventajosa para volúmenes de salida altos (ver [[2026-11-09-r2-sin-coste-de-egress]]). Cada lectura/escritura sigue facturándose como operación de clase A o B (ver [[2026-11-09-r2-clases-de-operacion-a-y-b]]).
