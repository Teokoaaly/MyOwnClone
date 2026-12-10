---
id: 2026-1105-lambda-el-pie-de-tabla-pasa-de-new-prices-a-these-prices
type: atom
certainty: solid
sources: [sources/2026-11-05-lambda-ai-pricing.md]
links: ["[[2026-1104-lambda-anuncia-precios-nuevos-con-vigencia-el-16-de-noviembre-de-2026]]", "[[2026-1105-lambda-los-precios-de-instances-suben-entre-13-y-15-por-ciento-no-un-dolar-uniforme]]", "[[2026-1104-lambda-la-tabla-de-precios-nuevos-muestra-las-mismas-cifras-que-las-capturas-anteriores]]"]
---

## Claim
El pie de las cuatro tablas de Instances cambia en una sola palabra: en la captura del 2026-11-05 la nota dice *"Plus applicable sales tax/VAT/GST. **These** prices take effect November 16, 2026, at 00:00 UTC. Until then, log in to your Lambda Cloud account to see current pricing."*, donde el 11-04 decía *"**New** prices take effect November 16, 2026, at 00:00 UTC…"*. La diferencia de wording coincide exactamente con el momento en que las cifras de la tabla **suben**: "these prices" ("estos precios") pasa a designar a las cifras que la página está mostrando, de modo que la tabla pasa a ser **el catálogo futuro**, y el precio que se cobra hasta el 2026-11-16 queda **solo visible tras login** — la propia página lo dice literalmente: *"log in to your Lambda Cloud account to see current pricing"*. La frase corta de los pies de cluster (*"plus applicable sales tax/VAT/GST"*) no cambia.

## Why It Matters
Resuelve la lectura de la captura anterior en el sentido que la fuente deja ver: el 11-04 la página anunciaba precios nuevos sin mostrarlos; el 11-05 **muestra los precios nuevos y los etiqueta como tales**. La regla operativa que el vault tenía abierta ("citar siempre 'precio publicado, vigente desde 2026-11-16'", fijada en [[2026-1104-lambda-anuncia-precios-nuevos-con-vigencia-el-16-de-noviembre-de-2026]]) queda ahora respaldada por la propia etiqueta "These prices" y por el hecho de que **el precio vigente hasta el 16 de noviembre no es público en el HTML**: cualquiera que quiera el precio que se está cobrando hoy tiene que autenticarse. Consecuencia para el corpus: **a partir de esta captura, el precio de Instances de Lambda es un precio futuro publicado, no un precio de mercado vigente**, y por eso las cifras anteriores (del 11-01 al 11-04) no son "precios antiguos equivocados" sino **el precio que sí se cobra hasta el 16 de noviembre** — dato que la fuente ya no muestra en abierto y que solo puede obtenerse por la vía autenticada.

## [FRICTION]
> [[2026-1104-lambda-anuncia-precios-nuevos-con-vigencia-el-16-de-noviembre-de-2026]] (escrita hace ~2 días) cita el pie de tabla como *"Plus applicable sales tax/VAT/GST. **New prices take effect November 16, 2026, at 00:00 UTC…"* y sostiene, en su `## Why It Matters`, que "**las de la tabla son las de después del 16 de noviembre de 2026, no las que se cobran hasta entonces**".
> Esta captura no desmiente esa conclusión pero **cambia la evidencia**: la frase "New prices" ya no es la que aparece; aparece "**These** prices", y la tabla **coincide** con esa frase, que es precisamente lo que faltaba el 11-04 para poder afirmarlo sin inferencia. El razonamiento del átomo viejo ("la tabla ya era la nueva" era una disyuntiva abierta) queda ahora confirmado por el wording y por el movimiento simultáneo de las cifras.
> Marcado para juicio humano, no auto-resuelto.

## Nota de método
Pies de tabla verbatim en `sources/2026-11-05-lambda-ai-pricing.md`: la nota larga aparece 4 veces (pestañas 8x, 4x, 2x y 1x de Instances) y la corta 2 veces (tablas de clusters B200 y H100). El `diff` frente a `sources/2026-11-04-lambda-gpu-pricing.md` muestra el cambio "New" → "These" en las 4 notas largas y ninguno en las cortas.
