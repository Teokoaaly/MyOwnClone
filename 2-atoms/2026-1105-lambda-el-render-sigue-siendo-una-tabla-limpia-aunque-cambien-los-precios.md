---
id: 2026-1105-lambda-el-render-sigue-siendo-una-tabla-limpia-aunque-cambien-los-precios
type: atom
certainty: solid
sources: [sources/2026-11-05-lambda-ai-pricing.md]
links: ["[[2026-1104-lambda-captura-reducida-a-las-tablas-sin-cromo-ni-pie-de-pagina]]", "[[2026-1105-lambda-los-precios-de-instances-suben-entre-13-y-15-por-ciento-no-un-dolar-uniforme]]", "[[2026-1105-lambda-el-pie-de-tabla-pasa-de-new-prices-a-these-prices]]"]
---

## Claim
La captura del 2026-11-05 conserva **exactamente la misma estructura de render que la del 2026-11-04**: 96 líneas (frente a 94, la diferencia son solo una línea en blanco inicial y el salto de línea final), `word_count: 920` en el frontmatter — **idéntico al de la captura anterior**, que también declara 920—, el mismo H1 "# AI cloud pricing", el mismo H2 "1-Click Clusters pricing" con sus dos tablas, el mismo H2 "Instances pricing", el mismo selector pegado en un token "8x4x2x1x" y las mismas cuatro tablas de Instances. No hay navegación, ni mega-menú, ni footer, ni bloque de cookies. Lo que cambia **no es la cobertura del render sino el contenido de las tablas**: precios y una palabra del pie de tabla.

## Why It Matters
Sirve de **control de calidad del dato**: al no cambiar ni una sola línea de estructura, se descarta la hipótesis alternativa de que el movimiento de cifras sea un artefacto de render (tabla truncada, columna perdida o fila partida). El cambio de precio del 2026-11-05 es **contenido real de la página**, no ruido de captura —algo que no se podía afirmar con el mismo margen en otras series del corpus, donde los renders alternan entre completo y reducido. Y confirma que el `word_count` del frontmatter no sirve como detector de cambios de precio: **920 palabras en ambas capturas con precios distintos**, así que el pipeline necesita el diff de tokens `$` para detectar cambios de tarifa, no el recuento de palabras.

## Nota de método
Conteos verificados con `wc -l` (`sources/2026-11-04-lambda-gpu-pricing.md` = 94, `sources/2026-11-05-lambda-ai-pricing.md` = 96) y lectura del frontmatter de ambos ficheros (ambos `word_count: 920`). El `diff` no muestra ninguna línea añadida o eliminada que no sea un precio, una URL de enlace o la palabra "New"→"These".
