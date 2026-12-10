---
id: 2026-1104-r2-tabla-de-precios-sin-cambios-en-cuarta-captura-del-slug
type: atom
certainty: solid
sources: [sources/2026-11-04-cloudflare-r2-storage.md]
links: ["[[2026-1031-cloudflare-r2-storage]]", "[[2026-1031-r2-clases-de-operacion-a-y-b]]", "[[2026-1031-r2-infrequent-access-cuesta-al-recuperar]]", "[[2026-1031-r2-egress-cero-contrasta-con-egress-de-workers]]"]
---

## Claim
La captura del 2026-11-04 de la página de producto R2 de Cloudflare vuelve a renderizar la tabla de precios completa **sin una sola variación** respecto a la del 2026-11-02: Standard Storage 10 GB-month gratis / **$0.015 / GB-month**; Standard Class A operations 1 millón gratis / **$4.50 / million requests**; Standard Class B operations 10 millones gratis / **$0.36 / million requests**; Infrequent Access Storage — / **$0.01 / GB-month**; Infrequent Access Class A operations — / **$9.00 / million requests**; Infrequent Access Class B operations — / **$0.90 / million requests**; Infrequent Access Data Retrieval — / **$0.01 / GB**. Es la **cuarta captura de esta URL** que muestra la misma tabla (2026-10-31, 2026-11-01, 2026-11-02 y 2026-11-04); el 2026-11-03 no capturó este slug, de modo que no hay quinta captura intermedia que comparar.

## Why It Matters
La tabla de R2 queda como **banda de referencia estable y citable** dentro del vault: los precios ya registrados en [[2026-1031-cloudflare-r2-storage]], [[2026-1031-r2-clases-de-operacion-a-y-b]] y [[2026-1031-r2-infrequent-access-cuesta-al-recuperar]] no son un snapshot que caduca al día siguiente, y el contraste con el competidor ya cuantificado en [[2026-1031-r2-egress-cero-contrasta-con-egress-de-workers]] sigue siendo el mismo: R2 a $0.015/GB-month sin coste de egreso frente a Backblaze B2 a $6.95/TB/mes con sobrecoste de egreso de $0.01/GB.

Resuelve además, con la fuente a la vista, el matiz que había quedado abierto sobre "egreso gratis": la página **sí renderiza las clases de operaciones y sus precios** en la misma tabla, junto al titular "Object storage without egress fees". Es decir, el coste marginal de R2 no es cero: es cero **por transferencia de salida**, pero cada lectura o escritura se factura como operación de clase B o clase A. La ausencia de cargo de egreso no equivale a ausencia de coste por uso.

## [FRICTION]
> [[2026-1031-r2-clases-de-operacion-a-y-b]] afirma que "las operaciones se clasifican en A (escritura/listado) y B (lectura)". La página de producto **no dice eso en ningún punto**: la tabla solo nombra "Standard Class A operations" y "Standard Class B operations" con sus precios y sus tramos gratuitos, sin definir qué cae en cada clase. La captura del 11-04, cuarta repetición de la misma tabla, confirma que esa definición no está en la fuente. Ambas no pueden ser completamente correctas: o el vault debe atribuir la definición A/B a la documentación de R2 (no a esta página), o debe marcarla como inferencia propia. Marcado para juicio humano, no auto-resuelto.

## Actualización 2026-11-05
Quinta captura de esta URL con la **misma tabla, sin ninguna variación** (2026-10-31, 2026-11-01, 2026-11-02, 2026-11-04 y 2026-11-05; el 11-03 no capturó el slug). La captura del 11-05 es **idéntica en contenido** a la del 11-04: el `diff` solo marca el campo `captured:`, una línea en blanco añadida tras el frontmatter y el salto de línea final (11886 → 11888 bytes). La fricción sobre las clases A/B **sigue abierta y sin resolver en el origen**: la quinta repetición confirma que la definición no aparece en esta página. Además, esta captura muestra que el bloque de precios **remite explícitamente a otra URL** — "View Storage & Data pricing details" → `cloudflare.com/plans/#developer-platform/storage`, que el vault no ha capturado nunca, lo que deja abierto dónde está la definición canónica (ver [[2026-1105-r2-la-tabla-de-precios-delega-en-una-url-de-plans-nunca-capturada]]).
