---
id: 2026-1105-hetzner-el-techo-max-mo-se-dispara-un-orden-de-magnitud
type: atom
certainty: solid
sources: [sources/2026-11-05-hetzner-cloud.md]
links: ["[[2026-1104-hetzner-max-mo-vuelve-a-negativo-el-cero-del-11-03-no-se-repite]]", "[[2026-1102-hetzner-techo-max-mo-de-cada-familia-varia-entre-capturas]]", "[[2026-1103-hetzner-cinco-capturas-estabilidad-catalogo-vs-widgets-dinamicos]]", "[[2026-1023-hetzner-escalera-de-precios-y-salto-a-dedicados]]"]
---

## Claim
La captura del **2026-11-05** renderiza los techos "max/mo." en una **magnitud nueva, un orden de magnitud por encima** de toda la serie previa: **Cost-Optimized € -344.90**, **Regular Performance € -373.98** y **General Purpose € -2,506.74**, frente a los **€ -27.93 / € -30.33 / € -203.90** del 2026-11-04. La serie por familia queda Cost-Optimized **€ -25.81 → € -31.19 → € -27.33 → € 0.00 → € -27.93 → € -344.90**, Regular Performance **€ -27.85 → € -33.80 → € -29.65 → € -35.97 → € -30.33 → € -373.98**, General Purpose **€ -187.46 → € -226.48 → € -199.05 → € -240.99 → € -203.90 → € -2,506.74** (capturas 10-22 → 10-31 → 11-02 → 11-03 → 11-04 → 11-05). Los precios "starting from" que acompañan a los tres bloques siguen siendo **€ 5.99 / € 6.49 / € 43.49 per month, excl. VAT**, sin ninguna modificación.

## Why It Matters
Rompe la lectura de "banda" que el vault tenía instalada: el techo dedicado ya no es "un orden de € 190–230/mes" sino que llega a **€ -2.506,74** en esta captura, y la familia de entrada pasa de vivir en el entorno de los **€ -25 / -31** a **€ -344,90**. Si alguien hubiera tomado el "max/mo." como dato de coste, esta captura lo habría distorsionado en un factor **×12,3** respecto del día anterior (€ 344,90 contra € 27,93) sin ningún anuncio de cambio de catálogo: el "starting from" de **€ 5,99/mes** sigue igual. Es la **séptima confirmación** de que el widget no es un precio (ver [[2026-1103-hetzner-cinco-capturas-estabilidad-catalogo-vs-widgets-dinamicos]]), y ahora con la evidencia más fuerte posible: **el ruido no está acotado ni en signo ni en magnitud**. Para el thread `escala-de-hosting-barato-y-el-limite-de-4-euros` la conclusión no se mueve —el único suelo firme es el "starting from" de **€ 5,99 ex-VAT** ([[2026-1023-hetzner-escalera-de-precios-y-salto-a-dedicados]], [[2026-1023-hetzner-presupuesto-4-euros-no-alcanza]])— pero refuerza el motivo para **no citar nunca el techo**.

## [FRICTION]
> [[2026-1102-hetzner-techo-max-mo-de-cada-familia-varia-entre-capturas]] (escrita hace 3 semanas) afirma que el techo de General Purpose "llega a un orden de **€ 190–230/mes**" y que "el 'salto a dedicados' de la escalera no es un escalón de € 43,49 sino una **banda** de entre ~€ 187 y ~€ 226/mes".
> Este átomo presiona esa creencia porque **el 2026-11-05 renderiza € -2,506,74 para la misma familia**, más de **diez veces** por encima del techo que ese átomo daba por válido y muy por encima del máximo histórico de € -240,99. La "banda" no era una banda: era la forma que tomaba el ruido mientras se movía dentro de un rango estrecho. La lectura correcta es la del átomo nuevo: **el valor no tiene banda, no tiene orden de magnitud y no tiene lectura monetaria**.
> Ambas no pueden ser completamente correctas: o el 11-05 es un render anómalo irrepetible, o la banda € 190–230 era un artefacto de cinco capturas anteriores. Marcado para juicio humano, no auto-resuelto.

## Nota de verificación
Transcripción literal de la captura: "starting from / € -344. / 90 / max/mo. / € 5.99 per month, excl. VAT" (Cost-Optimized), "€ -373. / 98 / max/mo. / € 6.49 per month" (Regular Performance), "€ -2,506. / 74 / max/mo. / € 43.49 per month" (General Purpose), en la primera repetición del carrusel; la segunda repetición da "€ -344. / 92", "€ -374. / 00" y "€ -2,506. / 74". La **semántica** de la cifra (precio del plan más caro de la familia, valor máximo de un slider, ahorro acumulado) **no está declarada por la página**: este átomo se apoya solo en la transcripción y en la comparación con las cinco capturas anteriores. La captura del 2026-11-01 no renderiza valores de techo, por lo que esa fecha no participa en la serie.
