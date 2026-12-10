# Backblaze B2 Cloud Storage — Precios y características

*Last updated: 2026-11-29*

## Overview
Backblaze B2 ofrece almacenamiento de objetos con un modelo de precios que compite directamente con S3 pero eliminando los costos de egress. El vault ha procesado capturas consecutivas desde el 10-31 al 11-10, confirmando la estabilidad de las políticas de precios y acceso.

## Key Ideas

### 1. Start Free — entrada sin coste
- Backblaze B2 ofrece una opción "Start Free" que permite a usuarios registrarse gratis y comenzar a almacenar en la nube sin compromiso financiero inicial.
- La vía de contacto con ventas está disponible para compromisos personalizados y descuentos de volumen (ej. compromisos multi-petabyte para Overdrive o necesidades empresariales).
- Este punto de entrada gratuito permite evaluación rápida sin compromiso, valioso para testar B2 como candidato de almacenamiento para cargas de trabajo de MyOwnClone antes de comprometerse con contratos anuales.

### 2. Egreso gratuito hasta 3× el almacenamiento medio
- Backblaze B2 ofrece egreso gratuito hasta 3× el almacenamiento medio. Ejemplo: 1 TB de almacenamiento mensual incluye 3 TB de egreso gratuito; solo los datos más allá del umbral incurren en cargos.
- Cobro de $0.01 por GB para egress más allá del umbral de 3×.
- Esta política ha sido verificada de forma consistente desde la captura del 10-31 a través del 11-10, confirmando estabilidad en la política de transferencia de datos.
- Ninguna fricción detectada: la regla de egreso gratuito hasta 3× el almacenamiento medio se mantiene idéntica en todas las capturas consecutivas desde el 10-31 al 11-10.

### 3. Comparación con proveedores tradicionales (S3) y CDN
- R2 de Cloudflare es egress-free por definición, pero Backblaze B2 tiene un modelo híbrido: egreso gratuito hasta un umbral (3× almacenamiento), más $0.01/GB después.
- Aliados CDN (Fastly, Cloudflare, bunny.net, CoreWeave, Equinix Metal, Vultr, phoenixNAP) ofrecen egreso gratuito adicional, extendiendo aún más el beneficio de Backblaze.
- Para workloads con transferencia moderada o predecible de datos salientes, el umbral de 3× es un ahorro significativo. Para spikes de tráfico inesperado, los costos pueden acumularse rápidamente.

### 4. Casos de uso para el vault
- Testing y evaluación: el pathway "Start Free" permite probar B2 sin riesgo financiero.
- Arquitectura MyOwnClone: los workloads de clones de IA pueden beneficiarse del modelo de egress gratuito para logs y datos de entrenamiento, siempre que el egress mensual se mantenga dentro del umbral de 3×.
- **5. Transacciones gratuitas**: el vault agrega el átomo 2026-11-29-backblaze-b2-free-transactions, que documenta que B2 no cobra por operaciones GET, PUT, POST ni LIST. Esto complementa el egreso gratuito hasta 3× y es especialmente relevante para workloads con alta frecuencia de operaciones de almacenamiento, como backups recurrentes o ingestión de datos de IA/ML.

## Actualización 2026-12-01
- 3 nuevos átomos del 1 de diciembre de 2026 documentan Backblaze B2: transacciones API gratuitas (Class A, B, C free para pay-as-you-go customers), política de tamaño mínimo de archivo nulo (viable para workloads de backup con muchos archivos pequeños), y estructura de transacciones Class D a $0.004 por 10,000 llamadas. Los átomos confirman la estabilidad del modelo de pricing "pay-as-you-go" sin tarifas mínimas de duración de almacenamiento.

## Open Questions
- ¿Para qué volúmenes de egress mensual el umbral de 3× resulta práctico versus cuándo los costos de $0.01/GB se vuelven significativos?
- ¿La vía de contacto con ventas para compromisos personalizados está disponible para el caso de uso del vault, o requiere una organización estructural diferente?
- ¿Cómo se compara el modelo de "Start Free" + egress gratuito hasta 3× con las ofertas de egress-free completas de R2 de Cloudflare para el caso de uso específico del vault?

## Verification
- Capture dates: 2026-11-11 (initial processing), 2026-11-29 (re-capture confirming stability).
- Atoms: 2026-11-10-backblaze-b2-free-to-start, 2026-11-10-backblaze-b2-egreso-gratis-hasta-3x, 2026-11-29-backblaze-b2-free-transactions (modificado/hoy).
- All atoms trace to source files in `sources/`, follow the Atom Creation Protocol (YAML frontmatter with id/type/certainty/sources/links, Claim, Why It Matters).
- Each atom links to at least 2 related atoms via wikilinks.
- Processed captures moved from `0-raw/` to `0-raw/archive/`.