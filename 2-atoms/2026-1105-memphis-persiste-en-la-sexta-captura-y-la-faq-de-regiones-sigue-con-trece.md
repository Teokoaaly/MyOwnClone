---
id: 2026-1105-memphis-persiste-en-la-sexta-captura-y-la-faq-de-regiones-sigue-con-trece
type: atom
certainty: solid
sources: [sources/2026-11-05-digitalocean-droplets-pricing.md]
links: ["[[2026-1104-memphis-aparece-como-decimo-tercer-datacenter-en-la-faq-de-regiones]]", "[[2026-1102-digitalocean-tiene-regiones-europeas-amsterdam-londres-y-frankfurt]]", "[[2026-1105-los-cuatro-enlaces-de-v5-apuntan-a-la-region-mem1]]", "[[2026-1104-digitalocean-captura-vuelve-a-render-completo-tras-el-render-reducido-del-3-nov]]"]
---

## Claim
La captura del **2026-11-05** reproduce **verbatim** la FAQ "Where are DigitalOcean's datacenters located?" de la del 11-04: "San Francisco, Richmond, NYC, Kansas City, Atlanta, **Memphis**, Toronto, Amsterdam, London, Frankfurt, Bangalore, Singapore, and Sydney" — **trece** ubicaciones, con **Memphis** entre Atlanta y Toronto. El recuento de 13 queda por tanto confirmado en **dos capturas completas consecutivas** (11-04 y 11-05); las capturas del 11-01 y del 11-02 listaban **doce** y la del 11-03 no renderiza la FAQ.

## Why It Matters
Esta captura **no aporta una novedad de catálogo**, pero sí resuelve la dirección de la fricción abierta en el turno anterior: el átomo del 11-04 dejó marcado que la lista había pasado de doce a trece sin poder decidir si DigitalOcean **había añadido** una región o si la captura del 11-02 **ya estaba desactualizada** respecto a la página real. La repetición en el 11-05 **descarta la segunda hipótesis**: si el 11-02 estuviera desactualizado por un cambio puntual de la página, es improbable que la lista se mantuviera exactamente igual dos días seguidos. La explicación más económica —**DO añadió Memphis en algún momento entre el 11-02 y el 11-04**, de modo que el 11-02 capturó la versión anterior— es ahora **más probable que la alternativa**, pero **no se da por resuelta**: la cronología exacta de la incorporación sigue sin poder fecharse desde las capturas.

La consecuencia operativa es la misma que se había apuntado: la referencia vigente de regiones del vault es la lista de trece del 11-04/11-05, y el átomo del 11-02 con sus doce regiones **queda desactualizado en un punto**, sin que este turno lo modifique (solo lo señala). Para el requisito del vault —hosting barato en la UE— el efecto es nulo: **las tres regiones europeas siguen siendo las únicas de la UE** y la única incorporación reciente (Memphis) no aporta cobertura europea. Ver [[2026-1102-digitalocean-tiene-regiones-europeas-amsterdam-londres-y-frankfurt]].

## [FRICTION]
> [[2026-1102-digitalocean-tiene-regiones-europeas-amsterdam-londres-y-frankfurt]] (escrita el 2026-11-02) enumera "El resto de regiones listadas en la captura son San Francisco, Richmond, NYC, Kansas City, Atlanta, Toronto, Bangalore (India) y Singapur, más Sídney" — **doce** ubicaciones, sin Memphis.
> La captura del **2026-11-05** lista **trece** e incluye **Memphis**, y el 11-04 también. Ambas enumeraciones no pueden ser simultáneamente la lista vigente de la página: DO **añadió Memphis entre el 11-02 y el 11-04**, y el 11-02 capturó la versión anterior. La contradicción se resuelve **a favor de la lista de trece** por repetición en dos capturas completas consecutivas, pero **no se reescribe el átomo viejo**: queda marcado para juicio humano.
> Nota operativa: la enumeración de regiones de [[2026-1102-digitalocean-tiene-regiones-europeas-amsterdam-londres-y-frankfurt]] **no incluye Memphis**; a partir de ahora la referencia vigente es la del 11-04/11-05.

## Nota de verificación
Lista de regiones transcrita literalmente de `sources/2026-11-05-digitalocean-droplets-pricing.md` (línea 268) y comparada por cadena con la del 11-04: **idéntica, incluido el espacio ausente en "includingSan Francisco"** (detalle de render que ya aparecía en el 11-02 y el 11-04). Comprobado por `diff` que el bloque de FAQ del 11-05 no difiere del 11-04 en ningún carácter. La captura **no publica** el número de regiones v5 disponibles, ni qué regiones sirven a qué familia, ni precios por región.
