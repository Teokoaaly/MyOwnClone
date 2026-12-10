---
id: 2026-1105-clerk-quinta-captura-identica-solo-captured-y-dos-bytes-de-blanco
type: atom
certainty: solid
sources: [sources/2026-11-05-clerk-pricing.md, sources/2026-11-04-clerk-pricing.md]
links: ["[[2026-1104-clerk-cuarta-captura-identica-byte-a-byte-a-la-del-11-01]]", "[[2026-1102-clerk-precios-sin-cambios-en-48-horas]]", "[[2026-1101-clerk-precios-base-hobby-pro-business]]", "[[2026-1105-deepgram-los-dos-bytes-de-diferencia-son-una-linea-en-blanco-y-un-salto-de-linea]]"]
---

## Claim
La captura del **2026-11-05** de `clerk.com/pricing` (558 líneas, 26.040 bytes, `word_count: 2994`) tiene un **texto de cuerpo idéntico** al de la del **2026-11-04** (556 líneas, 26.038 bytes) — la única diferencia son **dos bytes de espacio en blanco**: el `diff` solo arroja (1) la línea 3 del frontmatter (`captured: 2026-11-04` → `captured: 2026-11-05`), (2) una **línea en blanco adicional insertada tras el cierre del frontmatter** (el 11-05 es la **única** de las cinco capturas del slug que la tiene: el 11-04 pasa de `---` directamente a `[Skip to main content](...)`) y (3) un **salto de línea final** (el 11-04 terminaba en `...Support` sin `\n`). Los **2 bytes de diferencia** son exactamente esa línea en blanco (1 byte) más ese salto de línea final (1 byte). No cambia ni un precio, ni un tramo de sobrecoste, ni una celda de la feature matrix, ni una respuesta de la FAQ, ni el `word_count` declarado (2.994 en ambas).

## Why It Matters
Confirma por cuarta vez la estabilidad de la serie y, sobre todo, deja la **regla de comparación de bytes** escrita para este slug: el cuerpo de la captura del 11-05 es el **mismo render repetido** que el del 11-01, el 11-02 y el 11-04 (la del 10-31 sigue siendo parcial, 229 líneas), de modo que **cualquier cifra de Clerk ya atomizada es citable sin fecha de caducidad a corto plazo** y el número de identidad puede fixearse en el presupuesto con la misma confianza con que se fijaron los precios base ([[2026-1101-clerk-precios-base-hobby-pro-business]]). La consecuencia metodológica es simétrica a la del slug Deepgram: **un delta de bytes solo es señal si el `diff` muestra contenido**; aquí los 2 bytes son ruido de formato, exactamente el patrón ya documentado en [[2026-1105-deepgram-los-dos-bytes-de-diferencia-son-una-linea-en-blanco-y-un-salto-de-linea]], y por tanto **la conclusión honesta es un átomo de estabilidad, no de novedad** — ver también la serie de estabilidad ya registrada en [[2026-1102-clerk-precios-sin-cambios-en-48-horas]].

## Nota de verificación
Verificado con `diff sources/2026-11-04-clerk-pricing.md sources/2026-11-05-clerk-pricing.md` (salida: `3c3`, `6a7` y `557c558` con `\ No newline at end of file`), `wc -c` (26.038 → 26.040) y `wc -l` (556 → 558). md5: 11-04 `351f9282bb21e56cee40ba7450e7fcc6`, 11-05 `3cb191c55b85ed3a2ed74c4e4521938a`. **Discrepancia de recuento con la tabla del orquestador:** el 11-05 es la **quinta** captura del slug `clerk-pricing` (10-31, 11-01, 11-02, 11-04, 11-05 — el 11-03 no capturó esta URL), no la sexta como indica la nota de contexto; el propio átomo del 11-04 ya lo cuenta como "cuarta captura del slug". Verificado contra `sources/` y `0-raw/archive/`.
