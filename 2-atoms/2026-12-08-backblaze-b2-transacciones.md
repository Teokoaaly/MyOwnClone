---
id: 2026-12-08-backblaze-b2-transacciones
type: atom
certainty: solid
sources: [sources/2026-12-08-backblaze-cloud-storage-pricing.md]
links: ["[[2026-12-08-backblaze-b2-overdrive]]", "[[2026-12-08-backblaze-b2-precio-base]]"]
---

## Claim

Backblaze B2 ofrece "**Free transactions**": Class A, B, and C API calls are free for pay-as-you-go customers. Class D transactions cost $0.004 por 10,000 llamadas más los primeros 2,500 llamadas por día son gratis.

## Why It Matters

Las transacciones gratuitas (Clases A, B, C) hacen a B2 viable para cargas de trabajo con alta frecuencia de operaciones de metadatos, listado de directorios y operaciones de rutina sin incurrir en costes adicionales. El costo de la Clase D ($0.004 por 10,000 llamadas) se aplica a operaciones de tipo Select con escaneo complejo, que son menos frecuentes en patrones de backup y archival. Para el vault, esto significa que las operaciones de listing, stat y metadatos rutinarios no afectan el presupuesto operativo, mientras que los trabajos de análisis o recuperación selectiva tienen un coste marginal predecible y bajo. Este modelo de "free API calls" complementa el modelo de egress gratuito, haciendo que B2 sea especialmente rentable para casos de uso donde la coordinación de metadatos es constante pero el movimiento de datos es esporádico.

## [FRICTION]

> [[2026-1031-cloudflare-r2-storage]] documenta que R2 cobra $0.015/GB por todas las operaciones de lectura, independientemente del tipo de operación. B2's free tier for Classes A, B, C **contradice** la premisa de que todo acceso tiene un coste por GB asociado: las operaciones de metadatos rutinarias son gratuitas en B2 pero no en R2. Ambas pueden ser ciertas en sus respectivos dominios: R2's modelo cobra por cada GB leído sin distinguir tipo de acceso, mientras que B2 exime de coste las clases de operación más comunes (listing, retrieval estándar) y cobra solo por el caso de uso especializado (Select/escaneo profundo). Ambas no pueden ser completamente correctas para un caso de uso mixto que incluya tanto metadatos rutinarios como acceso selectivo pesado — el modelo de B2 resulta más económico para cargas de trabajo orientadas a metadatos, el de R2 para cargas de trabajo de transferencia de datos pura. Marcado para juicio humano, no auto-resuelto.

## 2026-12-08 — captura actualizada

La captura del 2026-12-08 **confirma sin cambios** la política de transacciones gratuitas: Class A, B, and C API calls siguen siendo gratuitas para clientes pay-as-you-go, y la Clase D cuesta $0.004 por 10,000 llamadas más los primeros 2,500 llamadas por día son gratis. No aparecen cambios en la estructura de precios de transacciones en esta captura completa de 2.934 palabras.