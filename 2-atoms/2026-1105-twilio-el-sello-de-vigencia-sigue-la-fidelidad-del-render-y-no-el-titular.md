---
id: 2026-1105-twilio-el-sello-de-vigencia-sigue-la-fidelidad-del-render-y-no-el-titular
type: atom
certainty: solid
sources: [sources/2026-11-05-twilio-sms-pricing.md]
links: ["[[2026-1104-twilio-el-titular-vuelve-al-del-1-de-noviembre-tras-el-del-2-y-3]]", "[[2026-1103-twilio-tercera-renderizacion-texto-plano-sin-algunas-secciones]]", "[[2026-1105-twilio-el-titular-break-even-fast-reaparece-por-tercera-vez]]"]
---

## Claim
El sello de vigencia de la página de precios de Twilio —**"Pricing current as of October 2026"** frente a **"SMS and RCS pricing current as of October 2026"**— **no sigue al titular, sigue a la fidelidad del render**. El inventario completo de las seis capturas lo demuestra:

| Captura | Titular | Sello de vigencia | Render |
|---|---|---|---|
| 11-01 | variante A | "Pricing current as of October 2026" | completo |
| 11-02 | variante B | "Pricing current as of October 2026" | completo |
| 11-03 | variante B | "SMS and RCS pricing current as of October 2026" | **texto plano** (`word_count: 610`) |
| 11-04 | variante A | "Pricing current as of October 2026" | completo |
| **11-05** | **variante B** | **"Pricing current as of October 2026"** | completo |

Es decir, el prefijo largo **"SMS and RCS pricing current…"** aparece **exactamente una vez**, en la única captura degradada, y la variante B aparece en tres capturas con **dos sellos distintos**. El sello no es por tanto una variante de copy más, sino un **artefacto del modo de extracción**.

## Why It Matters
Corrige una inferencia que el vault dio por buena y que este turno desmiente: el átomo del 11-04 ([[2026-1104-twilio-el-titular-vuelve-al-del-1-de-noviembre-tras-el-del-2-y-3]])EMPLazó el sello de vigencia junto al titular en la misma frase —*"El sello de vigencia también alterna"*— lo que sugería una rotación conjunta. La captura del 11-05 rompe esa correlación: **titular de variante B con sello de variante corta**, exactamente igual que la del 11-02. La consecuencia operativa es la que ya se había arrastrado para el resto de bloques ([[2026-1103-twilio-tercera-renderizacion-texto-plano-sin-algunas-secciones]]): **copy y render son dos ejes independientes**, y lo que "alterna" con la calidad del render es la forma del sello, no el mensaje comercial. En la práctica, un pipeline no debe inferir "la página cambió de variante" a partir del sello, ni "la página cambió de oferta" a partir de un titular: solo la cifra y la tabla son señales fiables.

## [FRICTION]
> [[2026-1104-twilio-el-titular-vuelve-al-del-1-de-noviembre-tras-el-del-2-y-3]] (escrita el 2026-11-04) afirma, al enumerar las diferencias entre la variante del 11-01/11-04 y la del 11-02/11-03, que **"El sello de vigencia también alterna"** junto con el titular.
> Esta nota presiona esa afirmación porque la captura del 11-05 rompe la correspondencia: con el **titular de la variante B** (la del 11-02 y el 11-03) el sello es el **corto** —"Pricing current as of October 2026"—, igual que en el 11-02, y no el largo. Es decir, la alternancia del sello no acompaña al titular: el sello largo aparece **solo** en la captura de texto plano del 11-03.
> Ambas no pueden ser completamente correctas: o el 11-05 renderiza una tercera combinación de copy que la tabla de deltas no contemplaba, o la correlación "titular ⇄ sello" del átomo viejo era una coincidencia de dos capturas. Marcado para juicio humano, no auto-resuelto: el átomo viejo conserva su texto original y su `certainty: solid` no se modifica.
