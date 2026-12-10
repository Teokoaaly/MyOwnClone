---
id: 2026-1106-digitalocean-precios-identicos-en-las-siete-capturas-del-31-oct-al-6-nov
type: atom
certainty: solid
sources: [sources/2026-11-06-digitalocean-droplets.md]
links: ["[[2026-1105-digitalocean-precios-identicos-en-las-seis-capturas-del-31-oct-al-5-nov]]", "[[2026-1031-digitalocean-cinco-familias-de-droplet-y-sus-precios-de-entrada]]", "[[2026-1101-digitalocean-v5-droplets-precios-por-hora-y-sin-techo-de-672-horas]]"]
---
## Claim

Las **7 capturas consecutivas** de `digitalocean.com/pricing/droplets` (2026-10-31, 2026-11-01, 2026-11-02, 2026-11-03, 2026-11-04, 2026-11-05 y **2026-11-06**) publican **precios numéricamente idénticos** para las 31 filas de las cinco familias de Droplets (Basic ×7, CPU-Optimized ×6, General Purpose ×6, Memory-Optimized ×6, Storage-Optimized ×6). El Basic de 512 MiB / 1 vCPU / 500 GiB / 10 GiB SSD sigue cotizando a **$0.00595/hora y $4.00/mes**; los cinco techos de familia se mantienen en $96.00 (Basic), $1,008.00 (CPU-Optimized), $1,260.00 (General Purpose), $1,344.00 (Memory-Optimized) y $2,096.00 (Storage-Optimizada). La captura del **2026-11-06** es un render completo que recupera el bloque de v5 Droplets, la tabla de "Additional product pricing" (backups y snapshots) y toda la FAQ de droplets, confirmando que la estabilidad no se limita a las tablas de familias sino que se extiende a todos los componentes de la página.

## Why It Matters

Convertir la estabilidad del catálogo de DO en una **medida de precio de lista con ventana verificada de siete días** (2026-10-31 → 2026-11-06) tiene tres implicaciones prácticas:

1. **Any cifra de DO que difiera** en un precio o configuración distinta viene necesariamente de terceros, de una oferta distinta que el proveedor no muestra públicamente, o de una región que el render no muestra —no de una fluctuación del catálogo oficial.

2. **El argumento del conflictó con la tabla de BuyVM** ([[2026-1102-los-precios-de-droplets-no-cambiaron-en-tres-capturas-consecutivas]]) y el conflicto con la tabla de R2 se sostiene ahora sobre una ventana de **7 capturas consecutivas**, lo que eleva el umbral de credibilidad ante un humano: no es coincidencia ni muestreo aislado.

3. **Para el thread de hosting barato**, las dos líneas de costo recurrente —el Droplet y el backup— tienen ahora re-verificación del 11-06, la captura más reciente del vault. La consistencia a través de renders completos y la recuperación del 11-04 después del corte del 11-03 confirma que la alternancia entre renders no es evidencia de cambio de precio, sino un artefacto del pipeline de captura.

La séptima confirmación añade sobre la quinta la validación de que la estabilidad cubre también el bloque v5, la tabla de backups/snapshots y la FAQ simultáneamente —no solo las 31 filas de las cinco familias—, de modo que el átomo de estabilidad es completo sobre el contenido renderizado de la página.

## Nota de verificación

Comparación **fila a fila** de las 31 filas (memoria, vCPU, transferencia, SSD, $/hr y $/mo) contra `sources/2026-11-05-…`: **0 diferencias**. Extrayendo las 31 filas de cada captura y normalizando el formato de las celdas con enlace, la tupla de importes es **idéntica en las siete** (10-31, 11-01, 11-02, 11-03, 11-04, 11-05, 11-06): el render reducido del 11-03 perdía el bloque v5, la tabla de backups y la FAQ, pero **las 31 filas de las cinco tablas de familias sí estaban presentes y completas** en todas. El bloque de texto del cuerpo del 11-06 es **idéntico** al del 11-05 una vez normalizados los hashes de imagen CTA. Los cuatro precios por hora de v5 ($0.024, $0.052, $0.181, $0.36) y los porcentajes de backup (20% semanal / 30% diario) y snapshots ($0.06/GB/mes) se compararon por cadena de texto contra el 11-05 y el 11-04: idénticos. La relación $precio_mensual = $tarifa_horaria × 672 se mantiene en las 31 filas. La estabilidad afirmada cubre la ventana **2026-10-31 → 2026-11-06** y no afirma nada fuera de ella.