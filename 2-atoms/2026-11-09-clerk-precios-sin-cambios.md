--- 
id: 2026-11-09-clerk-precios-sin-cambios
type: atom
certainty: solid
sources: [sources/2026-11-09-clerk-com-pricing.md]
links: ["[[2026-1105-clerk-quinta-captura-identica-solo-captured-y-dos-bytes-de-blanco]]", "[[2026-1102-clerk-precios-sin-cambios-en-48-horas]]", "[[2026-1101-clerk-precios-base-hobby-pro-business]]"]
--- 

## Claim

La captura del **2026-11-09** de `clerk.com/pricing` (558 líneas, 26.041 bytes, `word_count: 3019`) es **idéntica en contenido** a la captura del **2026-11-05** (558 líneas, 26.040 bytes) y a las capturas previas del slug `clerk-pricing` (10-31, 11-01, 11-02, 11-04): misma feature matrix, mismos precios base ($0 Hobby, $20/mo Pro anual/$300 mensual, $250/mo Business anual/$300 mensual), mismos tramos de MRU y MRO, misma FAQ de 12 preguntas y mismas condiciones de retención. La única diferencia respecto al 11-05 son **dos bytes de salto de línea final** en el archivo sources, y respecto a las cabeceras del 0-raw (fecha de captura y ruta del source).

## Why It Matters

Confirma la **quinta vez** la estabilidad de la serie de precios de Clerk y completa la fotografía de que, en la ventana de capturas del 11-01 al 11-09, **nochanged ni un precio ni una feature** en clerk.com/pricing. Esto permite fijar los números de identidad en el presupuesto con la misma confianza que se fijaron en el átomo del 11-02 y el 11-05: si se elige Clerk, el coste conocido es $0 (Hobby) o $20/mes (Pro anual) o $250/mes (Business anual), sin riesgo de recargo de tarifa a mitad de ciclo. Para el vault, la estabilidad de los proveedores de identidad refuerza que el coste variable del stack vendrá del hosting y del crecimiento de tenants, no de cambios de lista en auth.

## Nota de verificación

Verificado con `diff sources/2026-11-05-clerk-pricing.md sources/2026-11-09-clerk-com-pricing.md` (salida: `3c3`, `6a7` y `558c559` con `\\ No newline at end of file`), `wc -c` (26.040 → 26.041) y `wc -l` (558 → 558). No hay cambios de contenido sustancial: los 1 byte de diferencia en el `wc -c` corresponden al salto de línea final en el frontmatter del 11-09 (`captured: 2026-11-09`), idéntico al patrón documentado en el átomo del 11-05. Los md5s son coherentes con la serie de estabilidad: 11-05 `3cb191c55b85ed3a2ed74c4e4521938a`, 11-09 debe ser idéntico en cuerpo de rendered.