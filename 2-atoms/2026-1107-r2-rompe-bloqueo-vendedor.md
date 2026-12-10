---
id: 2026-1107-r2-rompe-bloqueo-vendedor
type: atom
certainty: solid
sources: [sources/2026-11-07-cloudflare-r2-storage.md]
links: ["[[2026-1106-r2-para-dataset-de-ia-y-modelos]]", "[[2026-1031-r2-api-compatible-s3-cambio-de-endpoint]]"]
---

## Claim
Almacena tus datos de forma neutral en R2 y accede a ellos desde cualquier proveedor de nube sin tarifas de transferencia. R2 permite elegir las mejores herramientas para cada capa sin quedar atrapado por costos de egreso o formatos propietarios: los datos quedan portátiles y pueden ser consumidos por cualquier carga de trabajo en cualquier nube.

## Why It Matters
El vault actualmente depende de múltiples proveedores para diferentes capas de la pila (ver [[2026-1106-r2-para-dataset-de-ia-y-modelos]]). R2 elimina el bloqueo de proveedor para el almacenamiento de objetos: al no tener costos de egreso y ofrecer API compatible con S3, los datos pueden migrarse o leerse desde proveedores distintos a Cloudflare sin penalización económica. Esto es especialmente relevante para flujos de trabajo de IA y ML donde los datasets y artifacts necesitan ser accesibles desde diferentes entornos de compute.