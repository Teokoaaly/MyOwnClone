---
id: 2026-1201-lambda-precio-impuestos
type: atom
certainty: solid
sources: [sources/2026-12-01-lambda-ai-pricing.md]
links: ["[[2026-1104-lambda-la-nota-de-precios-nuevos-no-aparece-en-las-tablas-de-clusters]]", "[[2026-1105-lambda-los-precios-de-instances-suben-entre-13-y-15-por-ciento-no-un-dolar-uniforme]]"]
---

## Claim
Todas las precios de Lambda AI incluyen el aviso "Plus applicable sales tax/VAT/GST": las tablas de Instances tienen un pie de página con la vigencia del nuevo precio desde el 16 de noviembre de 2026 a las 00:00 UTC, mientras que las tablas de 1-Click Clusters mantienen el aviso corto sin fecha de vigencia, lo que indica que los precios de cluster no han sufrido un cambio anunciado recientemente.

## Why It Matters
Para el vault, este detalle de impuestos significa que cualquier cita de precio Lambda debe añadir ~15-20% dependiendo de la jurisdicción fiscal del usuario: el aviso de vigencia del 16-Nov-2026 para Instances afecta a todo el histórico previo al 16-Nov-2026, mientras que la ausencia de fecha en Clusters sugiere que sus precios ($9.86/$9.36/$8.87 B200; $6.16/$5.85/$5.54 H100) son estables desde capturas anteriores sin cambio oficial anunciado.

## [FRICTION]
No hay fricción detectada: el aviso "Plus applicable sales tax/VAT/GST" es idéntico en ambas tablas y en todas las capturas recientes, y el átomo `2026-1104-lambda-la-nota-de-precios-nuevos-no-aparece-en-las-tablas-de-clusters` aclara ya que no hay fricción — la ausencia de fecha en clusters es un hueco de comunicación, no un dato de precio contradictorio.
