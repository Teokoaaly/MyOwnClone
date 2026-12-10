---
id: 2026-12-08-r2-s3-compatible
type: atom
certainty: solid
sources: [sources/2026-12-08-cloudflare-r2.md]
links: ["[[2026-12-02-r2-s3-compatible-api]]", "[[2026-12-01-r2-api-s3-compatible]]"]
---

## Claim
R2 expone APIs compatibles con S3: se pueden usar herramientas y SDKs existentes sin necesidad de reescribir el código, lo que facilita la adopción y migración.

## Why It Matters
Esta compatibilidad S3 permite a los desarrolladores mantener sus pilas tecnológicas actuales mientras aprovechan las ventajas de R2 (sin costos de egress, infraestructura global). Evita el bloqueo de proveedor al no requerir reescrituras de SDK o cambios en los puntos de conexión. Los equipos pueden migrar simplemente cambiando los endpoints y credenciales.

## [FRICTION]
> La captura 2026-12-02-cloudflare-products-r2.md afirma que R2 "expose S3 compatible APIs: use your existing tools without a rewrite." Esto es consistente con la captura 2026-11-30-r2-api-s3-compatible-mc.md que también menciona la compatibilidad S3, validando que esta afirmación se repite y confirma a través de múltiples capturas del producto.
---