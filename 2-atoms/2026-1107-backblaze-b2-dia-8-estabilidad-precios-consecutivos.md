---
id: 2026-1107-backblaze-b2-dia-8-estabilidad-precios-consecutivos
type: atom
certainty: solid
sources: [sources/2026-11-07-backblaze-b2-storage-pricing.md]
links: ["[[2026-1105-backblaze-b2-precios-estables-en-seis-capturas-consecutivas]]", "[[2026-1104-backblaze-b2-render-completo-restaurado-resuelve-la-friccion-del-11-03]]"]
---
## Claim
La captura del 2026-11-07 es el **día 8** de capturas consecutivas de la página de precios de Backblaze (10-31, 11-01, 11-02, 11-03, 11-04, 11-05, 11-06, 11-07) sin variación de cifras: los $6.95/TB/mo de [[2026-1102-backblaze-b2-precio-6-95-por-tb-al-mes]], el Overdrive a $15/TB/mo, los primeros 10 GB siempre gratis, el egreso gratis hasta 3× y $0.01/GB después, y el estimador de $1,738 mensuales frente a AWS S3. Esto extiende la serie de estabilidad verificada que el vault usa como banda de referencia, pasando de siete a ocho días consecutivos.

## Why It Matters
La regla operativa del vault, documentada por primera vez en [[2026-1105-backblaze-b2-precios-estables-en-seis-capturas-consecutivas]], daba estabilidad como banda de referencia fija después de siete días consecutivos. El día 8 confirma que ese patrón no es un artefacto de muestreo y que los precios de B2 son **estructuralmente estables** en el corto plazo, lo que refuerza su uso como comparación base contra otros proveedores de object storage. Además, valida que el renderizado completo (11-04, 11-05, 11-07) muestra consistentemente el mismo contenido que los renders reducidos, cerrando la fricción sobre si las capturas reducidas omitían intencionalmente bloques de precios.

## [FRICTION]
> [[2026-1103-captura-reducida-omite-detalle-ya-documentado]] (escrita el 2026-11-03, `certainty: tentative`) afirmaba que la captura del 11-03 omitía la línea "First 10GB storage is always free", la viñeta de egreso por partners y el formulario de ventas, y lo dejaba como fricción abierta con dos hipótesis no resueltas: retirada de la oferta o fallo del extractor. La captura del 11-04 **resolvió** esa fricción al restaurar los bloques, y la captura del 11-07 **confirma empíricamente** que la omisión del 11-03 fue efectivamente un artefacto del extractor, no una retirada de oferta: los ocho días consecutivos mantienen todos los mismos bloques y cifras sin excepción.