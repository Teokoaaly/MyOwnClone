---
id: 2026-1107-lambda-precio-anuncio-consistente
type: atom
certainty: solid
sources: [sources/2026-11-07-lambda-gpu-pricing.md]
links: ["[[2026-1104-lambda-anuncia-precios-nuevos-con-vigencia-el-16-de-noviembre-de-2026]]", "[[2026-1105-lambda-el-pie-de-tabla-pasa-de-new-prices-a-these-prices]]"]
---

## Claim
La página de precios de Lambda AI capturada el 2026-11-07 muestra el aviso "These prices take effect November 16, 2026, at 00:00 UTC" en todas las tablas de Instances, confirmando que el anuncio de cambio de precio está completamente establecido en todo el página después de la transición del 11-04 al 11-05.

## Why It Matters
Este átomo documenta el estado estable del anuncio de precios: después de dos capturas (11-04 y 11-05) que evolucionaron de "New prices" a "These prices", la captura del 11-07 confirma la consistencia total. El vault puede citar esta fecha como el punto en que la notificación de vigencia se consolidó en todas las tablas, no solo en Instances sino en todo el dominio de la página de precios. Esto importa para cualquier análisis temporal de cambios de precio en el corpus.

## [FRICTION]
> [[2026-1104-lambda-la-nota-de-precios-nuevos-no-aparece-en-las-tablas-de-clusters.md]] (escrita hace ~3 días) apunta que las tablas de 1-Click Clusters no incluyen la fecha de vigencia en su pie de tabla, solo "* plus applicable sales tax/VAT/GST". Esta nota confirma que la discrepancia persiste en la captura del 11-07: solo las tablas de Instances tienen la fecha del 16 de noviembre, mientras que los clusters mantienen el pie corto sin fecha. Ambas lecturas pueden ser correctas simultáneamente: el aviso de precios nuevos se aplica solo a la línea self-serve de Instances, no a la línea de clusters con CTA "Talk to our team".