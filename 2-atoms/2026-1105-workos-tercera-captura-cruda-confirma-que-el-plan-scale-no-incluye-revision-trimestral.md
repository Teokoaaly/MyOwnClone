---
id: 2026-1105-workos-tercera-captura-cruda-confirma-que-el-plan-scale-no-incluye-revision-trimestral
type: atom
certainty: solid
sources: [sources/2026-11-05-workos-pricing.md]
links: ["[[2026-1104-workos-el-render-de-soporte-confirma-que-scale-no-incluye-revision-trimestral]]", "[[2026-1102-workos-el-plan-scale-perdio-revision-trimestral-y-configuracion]]", "[[2026-1101-workos-plan-scale-de-soporte-1000-al-mes]]"]
---

## Claim
La captura del **2026-11-05** de `workos.com/pricing` es la **tercera captura cruda** del slug que renderiza la sección de soporte, y vuelve a situar **"Quarterly architecture review"** (línea 493) y **"End-user configuration support"** (línea 495) **exclusivamente en el "Enterprise plan"**, mientras el "Scale plan" (líneas 478-486) se limita a Video calls, Private Slack channel, Technical onboarding guidance y Guaranteed response SLAs. El bloque sigue publicando la escala de niveles **sin ningún precio**: no aparecen "$1.000", "$1,000", "P1", "P2" ni "Pacific Time" en el fichero. Las tres capturas crudas con sección de soporte (10-31, 11-04, 11-05) coinciden; las dos únicas capturas que muestran la tabla de tres columnas con el precio de **$1.000/mes** para Scale son las condensadas del 11-01 y 11-02, y la tabla del 11-01 difiere de la del 11-02 justamente en esas dos celdas.

## Why It Matters
La evidencia se cierra por acumulación: **tres volcados crudos independientes** (10-31, 11-04, 11-05) coinciden en que la revisión de arquitectura trimestral y el soporte de configuración end-user **no** están en el plan Scale, mientras que la tabla del 11-01 —la única fuente que los incluye— es también la única que difiere de su gemela del 11-02. La hipótesis más parsimoniosa sigue siendo que **la tabla condensada del 11-01 transcribió mal esas dos celdas** y que no hubo ningún cambio real de oferta el 11-02, tal como ya se sostenía con dos volcados crudos en [[2026-1104-workos-el-render-de-soporte-confirma-que-scale-no-incluye-revision-trimestral]].

La consecuencia operativa no cambia y es la que más pesa: **el plan Scale de $1.000/mes sigue sin ninguna captura cruda que lo respalde**, en el slug con tres volcados crudos y dos condensaciones. El vault debe citarlo como "precio reportado en captura condensada", nunca como precio verificado en la página — y la fricción abierta en [[2026-1102-workos-el-plan-scale-perdio-revision-trimestral-y-configuracion]] frente a [[2026-1101-workos-plan-scale-de-soporte-1000-al-mes]] permanece abierta en su segunda mitad: los **tiempos P1 = 1 hora hábil y P2 = 3 horas hábiles** y el horario lunes-viernes 6:00–17:00 Pacific Time **no aparecen en ninguna captura cruda**, ni siquiera en esta sexta.

Para el producto del vault, esto significa que el valor diferencial del plan de soporte de WorkOS se reduce a **accesibilidad** (videollamadas, Slack privado, onboarding técnico, SLAs de respuesta garantizados) y que la revisión de arquitectura con un ingeniero —el entregable que un cliente enterprise valoriza de verdad— queda detrás de un contrato Enterprise de precio no publicado.

## [FRICTION]
> [[2026-1101-workos-plan-scale-de-soporte-1000-al-mes]] afirma que el plan Scale a $1.000/mes incluye "revisión de arquitectura trimestral" y "soporte de configuración para end-users", y le asigna "P1 en 1 hora hábil y P2 en 3 horas hábiles" con horario lunes-viernes 6:00–17:00 Pacific Time.
> Este átomo presiona esa creencia en la primera mitad con **tres fuentes crudas** (10-31, 11-04, 11-05) que omiten ambas filas en Scale y las dejan solo en Enterprise, alineándose con la tabla del 11-02; y confirma que el **precio de $1.000/mes tampoco aparece** en ninguna de esas tres.
> Ambas no pueden ser simultáneamente correctas: o la tabla condensada del 11-01 transcribió mal esas dos celdas, o la oferta del plan Scale cambió entre el 10-31 y el 11-02 (y volvió a cambiar antes del 10-31 o el 11-04, lo que es improbable). Marcado para juicio humano, no auto-resuelto. En la segunda mitad (los tiempos P1/P2 y el horario hábil) **no hay conflicto**: ninguna captura cruda del vault lo publica, así que ese dato sigue apoyándose solo en el 11-01.

## Nota de verificación
sources/2026-11-05-workos-pricing.md: "## Support SLAs" (463), "### Included for all accounts" (467), "### Scale plan" (478-486), "### Enterprise plan" (489-496) con "Quarterly architecture review" (493) y "End-user configuration support" (495), "View support plans" (500). Búsqueda de "1,000|1000/mo|P1|P2|Pacific" en el fichero: la única coincidencia es "- First 1,000 checks" (419, bloque Radar); cero coincidencias para P1, P2 y Pacific. Fuentes del 11-04: 462 / 466 / 477-486 / 488-496 con las mismas dos filas en Enterprise (492 y 494).
