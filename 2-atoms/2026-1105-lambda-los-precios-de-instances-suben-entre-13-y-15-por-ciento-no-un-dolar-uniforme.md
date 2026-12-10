---
id: 2026-1105-lambda-los-precios-de-instances-suben-entre-13-y-15-por-ciento-no-un-dolar-uniforme
type: atom
certainty: solid
sources: [sources/2026-11-05-lambda-ai-pricing.md]
links: ["[[2026-1105-lambda-el-alza-no-alcanza-a-las-filas-de-consumo-de-menos-de-2-29]]", "[[2026-1101-lambda-precio-sube-al-encoger-la-instancia]]", "[[2026-1104-lambda-la-tabla-de-precios-nuevos-muestra-las-mismas-cifras-que-las-capturas-anteriores]]"]
---

## Claim
La tabla de Instances del **2026-11-05 muestra por primera vez precios distintos** de los de las cinco capturas anteriores: el B200 8x pasa de $6,69 a **$7,69**, el H100 8x de $3,99 a **$4,59**, el A100 80 GB 8x de $2,79 a **$3,19**, los B200 SXM6 de $6,79/$6,89/$6,99 a **$7,79/$7,89/$7,99**, los H100 SXM de $4,09/$4,19/$4,29 a **$4,69/$4,79/$4,89**, el H100 PCIe 1x de $3,29 a **$3,79** y el GH200 1x de $2,29 a **$2,59**. El incremento **no es uniforme**: en términos relativos va de **+13,1 % (GH200)** a **+15,2 % (H100 PCIe)**, con el B200 en torno a **+14,7–15,0 %** y los H100 SXM en **+13,9–14,7 %**. En dólares absolutos el salto va de **+$0,30** (GH200) a **+$1,00** (los B200). La escalera interna de Instances se conserva: el precio por GPU/hora **sigue subiendo al encoger la instancia** (H100 SXM $4,59 → $4,69 → $4,79 → $4,89 en 8x/4x/2x/1x, paso de $0,10 entre niveles), pero en términos relativos ese sobreprecio se comprime (H100 8x→1x: +7,5 % antes, **+6,5 %** ahora; B200: +4,5 % antes, **+3,9 %** ahora).

## Why It Matters
La serie de "precios idénticos" del slug se rompe aquí: por primera vez el corpus de Lambda aporta una **cifra nueva**, y la consecuencia operativa es que **toda cita de precio de Lambda anterior al 2026-11-05 queda desactualizada en las filas de gama alta** y ha de fecharse ("precio publicado en la captura del 2026-11-05, vigente desde el 2026-11-16"). Además, el patrón relativo —subida ~+14-15 %— sugiere una **recalificación tarifaria general y no un ajuste de una fila**, aunque la fuente no declara ningún porcentaje: no hay que escribir "+15 %" como si fuera el claim de Lambda, porque la página no lo dice en ninguna parte. Y para el eje de coste del vault, el H100 8x pasa de $31,92/hora a **$36,72/hora** (8 GPUs × $4,59), es decir **~$26.806/mes** a 24/7 frente a los ~$23.302/mes que se citaban hasta ahora.

## [FRICTION]
> [[2026-1104-lambda-la-tabla-de-precios-nuevos-muestra-las-mismas-cifras-que-las-capturas-anteriores]] (escrita hace ~2 días) afirma que "**las cifras que muestra son exactamente las mismas de las capturas previas**" y que "el anuncio de cambio de precio **no viene acompañado de ninguna cifra distinta** en la página pública", y en su bloque `## [FRICTION]` sostiene que la lectura vigente es que las cifras de la tabla **ya eran las nuevas**.
> Esta captura la desmiente en el punto central: la tabla del 2026-11-05 **sí** muestra cifras distintas de las cinco anteriores, y son **más altas**, lo que contradice tanto la afirmación de identidad como la disyuntiva que ese átomo dejó abierta (o el aviso se refiere a algo no publicado, o las cifras de la tabla ya eran las nuevas). Lo que la captura del 11-05 resuelve es la segunda rama con prueba directa: **las cifras de la tabla son las nuevas**, y hasta el 2026-11-16 se cobran otras (solo visibles logueado, según el pie de tabla).
> Ambas no pueden ser completamente correctas. Marcado para juicio humano, no auto-resuelto.

## Nota de método
Los valores de origen y destino son verbatim de `sources/2026-11-04-lambda-gpu-pricing.md` y `sources/2026-11-05-lambda-ai-pricing.md`; los porcentajes y los importes por hora/mes son aritmética sobre esas cifras. La afirmación "+13-15 %" es una **medición del vault sobre la tabla**, no una frase de la fuente. Nota: la caracterización del delta como "subida de $1,00/GPU en todas las filas" no se sostiene —solo los B200 suben $1,00—; los importes por fila sí son los verificados aquí.
