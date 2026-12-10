---
id: 2026-11-29-r2-sin-lock-in
type: atom
certainty: solid
sources: [sources/2026-11-29-cloudflare-r2-storage.md]
links: ["[[2026-11-09-r2-api-s3-compatible]]", "[[2026-11-10-backblaze-b2-vs-aws-s3-53-ahorro]]"]
---

## Claim
R2 permite romper el lock-in con el proveedor de nube: al usar APIs S3-compatibles, los datos y herramientas pueden moverse entre proveedores sin reescribir la aplicación. R2 puede sentarse frente a proveedores de storage legacy y copiar objetos progresivamente según se solicite.

## Why It Matters
La captura del 2026-11-29 incluye el caso de uso "Break free from cloud vendor lock-in — access from any cloud provider" y "Migration without risk: Configure R2 to pull objects from existing provider as requested". La compatibilidad S3 significa que cambiar de proveedor de object storage es una variable de configuración (endpoint URL, credenciales) y no requiere reescribir el código de aplicación. Para proyectos como MyOwnClone, esto permite pasar de AWS S3 a R2 (o viceversa) modificando una sola línea de configuración, evaluando costes reales de almacenamiento y egresos en cada proveedor, y migrando objetos de forma incremental. El patrón de migración progresiva —copiar objetos bajo demanda en lugar de bulk transfer— reduce el riesgo y el coste operativo de la transición. Esto es particularmente valioso para equipos que empiezan en un hipervisor y necesitan flexibilidad para cambiar a medida que crecen o evalúan ofertas de competidores (ver [[2026-11-10-backblaze-b2-vs-aws-s3-53-ahorro]]).
