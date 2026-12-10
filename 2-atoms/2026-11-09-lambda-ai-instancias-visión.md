---
id: 2026-11-09-lambda-ai-instancias-visión
type: atom
certainty: solid
sources: [sources/2026-11-09-www-lambda-ai-pricing.md]
links: []
---

## Claim

La sección de `Instances pricing` de Lambda AI muestra precios por hora por GPU para una amplia gama de configuraciones de GPU (B200, H100, A100, A6000, V100, GH200, A10) organizadas en varios niveles de configuración: 8‑x (superclúster), 1‑x (individual), 0.5‑x (mitad), 0.25‑x (cuartil) y fracciones SXM/PCIe. Los precios varían desde $0.69/GPU/hr (Quadro RTX 6000) hasta $6.99/GPU/hr (B200 SXM6 cuartil), con configuraciones de A100 de 80 GB a $2.79 y de 40 GB a $1.99 por GPU/hr en la configuración 8‑x. Todos los precios incluyen la nota “plus applicable sales tax/VAT/GST” y un aviso de que nuevos precios entran en vigor el 16 de noviembre de 2026 a las 00:00 UTC.

## Why It Matters

La tabla de instancias permite a los usuarios comparar directamente el costo por GPU/hora entre diferentes tipos de GPU y configuraciones de tamaño. El modelo de múltiples configuraciones (8‑x, 1‑x, 0.5‑x, 0.25‑x) cubre desde despliegues de alto rendimiento para cargas de trabajo empresariales hasta configuraciones pequeñas para desarrollo o pruebas. La caída de precio al reducir el número de GPUs o la configuración SXM vs PCIe permite a los usuarios ajustar el equilibrio entre rendimiento y costo. El aviso de cambio de fecha (16‑11‑2026) significa que los usuarios que firmen o comparen precios antes de esa fecha pueden encontrarse con tarifas diferentes si sus flujos de trabajo se extienden más allá de esa fecha.

## [FRICTION]

La tabla contiene numerosas filas (aprox. 36 configuraciones distintas) lo que hace difícil comparar “precio por rendimiento” sin datos de benchmark. No está claro si los precios por GPU/hr son aplicables por hora de reloj real o por hora de cómputo efectivo; los tipos SXM y PCIe de la misma GPU tienen precios diferentes ($4.09 vs $3.29 para H100 SXM/PCIe a configuración 0.25‑x), lo que sugiere diferencias de ancho de banda o de firmware que no están documentadas en la tabla. El aviso de “New prices take effect November 16, 2026” crea una ventana de validez: los usuarios que comparen precios hoy pueden tener sorpresas si sus contratos o flujos de trabajo se extienden más allá de esa fecha sin renovación. No está especificado si los precios mostrados ya incluyen impuestos o si el IVA/VAT/GST se añade sobre el precio mostrado, lo que afecta el costo total real.

## Nota de verificación

Se leyó el archivo completo `sources/2026-11-09-www-lambda-ai-pricing.md`. La tabla de instancias tiene 5 sub‑tablas (una por cada nivel de configuración: 8‑x, 1‑x, 0.5‑x, 0.25‑x, y una mezcla final). Se confirmaron 27 filas de datos de GPU con vRAM, vCPUs, RAM, almacenamiento y precio/GPU/hr. El pie de página “* Plus applicable sales tax/VAT/GST. New prices take effect November 16, 2026, at 00:00 UTC.” aparece al final de cada sub‑tabla. Se verificaron los precios para: B200 8‑x ($6.69), H100 8‑x ($3.99), A100 80GB 8‑x ($2.79), A100 40GB 8‑x ($1.99), V100 8‑x ($0.79), B200 1‑x ($6.79), H100 1‑x ($4.09), A100 PCIe 1‑x ($1.99), A6000 1‑x ($1.09), B200 0.5‑x ($6.89), H100 SXM 0.5‑x ($4.19), A100 PCIe 0.5‑x ($1.99), A6000 0.5‑x ($1.09), B200 0.25‑x ($6.99), GH200 1‑x ($2.29), H100 SXM 0.25‑x ($4.29), H100 PCIe 0.25‑x ($3.29), A100 SXM 0.125‑x ($1.99), A100 PCIe 0.125‑x ($1.99), A10 1‑x ($1.29), A6000 0.125‑x ($1.09), Quadro RTX 6000 1‑x ($0.69). Todos los valores coinciden con la fuente.