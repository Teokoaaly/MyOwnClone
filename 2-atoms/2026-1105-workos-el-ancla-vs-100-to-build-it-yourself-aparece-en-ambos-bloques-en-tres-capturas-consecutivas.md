---
id: 2026-1105-workos-el-ancla-vs-100-to-build-it-yourself-aparece-en-ambos-bloques-en-tres-capturas-consecutivas
type: atom
certainty: solid
sources: [sources/2026-11-05-workos-pricing.md]
links: ["[[2026-1103-workos-vs-100-para-construir-sso-o-scim-uno-mismo]]", "[[2026-1104-workos-precios-estables-en-cinco-capturas]]", "[[2026-1105-workos-sexta-captura-con-cuerpo-byte-identico-a-la-del-11-04]]"]
---

## Claim
El literal de venta **"vs $100 to build it yourself"** aparece en la captura del **2026-11-05** de `workos.com/pricing` en **dos** lugares: bajo el calculador de **Single Sign-On** (línea 151) y bajo el de **Directory Sync** (línea 254). Es el **tercer** volcado crudo consecutivo en el que aparece en ambos bloques (11-03: líneas 83 y 131; 11-04: 150 y 253; 11-05: 151 y 254), frente al volcado crudo del **2026-10-31**, donde aparecía **solo una vez**, en el bloque de Directory Sync (línea 195). Las capturas **condensadas** del 11-01 y del 11-02 **no contienen el literal en ninguna forma**.

## Why It Matters
Esto **resuelve por acumulación** una fricción abierta en [[2026-1104-workos-precios-estables-en-cinco-capturas]], que señalaba que el ancla de venta "$100" solo estaba en el bloque de SSO a partir del 11-03 y no en el del 10-31, dejando abierta la duda de si se tratara de una transcripción o de un cambio de la página. Con **tres volcados crudos consecutivos** (11-03, 11-04, 11-05) mostrando el ancla en los dos bloques, la lectura correcta es la de un **elemento estable de la página en el formato de volcado crudo**, no de un artefacto de un día.

La segunda lectura es la que importa para el modelo de costes: **el ancla "construirlo tú cuesta $100" es la vara de comparación explícita que WorkOS usa frente a su propia tarifa**, y funciona en los dos productos de conexión por cliente (SSO y Directory Sync), que son los únicos del catálogo con coste relevante para un producto multi-tenant. Comparada con la escalera de precios —$125/ea en el tramo 1-15, $100/ea en 16-30, $80/ea en 31-50, $65/ea en 51-100 (ver [[2026-1031-workos-sso-escalera-de-conexiones-125-100-80-65]])—, la conclusión operativa de [[2026-1103-workos-vs-100-para-construir-sso-o-scim-uno-mismo]] se mantiene y se refuerza: **la primera conexión cuesta $25 más que el ancla** ("construirlo tú"), y el argumento de la página solo se vuelve sólido a partir de la segunda conexión ($100) y claramente desde la tercera ($80). Es decir, la economía de WorkOS para el cliente B2B exige **más de un cliente enterprise** para que su propio argumento se cumpla — la decisión de identidad es una decisión sobre el pipeline B2B, no sobre la plataforma.

Nota de forma: la presencia del ancla está correlacionada con el **formato de captura**, no con la fecha —las dos capturas condensadas (tablas markdown) no la traían. El vault no debe citar "el ancla aparece en ambos bloques" como un hecho de la página sin especificar que se leyó en un volcado crudo.

## [FRICTION]
> [[2026-1103-workos-vs-100-para-construir-sso-o-scim-uno-mismo]] apoya la afirmación de que el literal "vs $100 to build it yourself" aparece en el pie de **ambos** calculadores (SSO y Directory Sync) **solo en la captura del 2026-11-03**.
> Este átomo presiona esa creencia en un punto de respaldo, no de contenido: la captura cruda del **2026-10-31** lo traía **una sola vez** (línea 195, bloque Directory Sync) y **no** en el bloque de SSO, y las capturas condensadas del **11-01** y **11-02** no lo traían en ninguna forma.
> Ambas no pueden ser simultáneamente correctas si se leen como "el ancla estuvo siempre en ambos bloques": en el 10-31 no estaba en SSO, y en las condensadas no está en ninguno. Marcado para juicio humano, no auto-resuelto, aunque el 11-05 reduce mucho el peso de la duda: con tres volcados consecutivos el ancla en ambos bloques es el estado estable. La lectura operativa del átomo viejo (**la primera conexión a $125 supera el ancla de $100**) **no se ve afectada**: sigue siendo cierto en ambos bloques.

## Nota de verificación
sources/2026-11-05-workos-pricing.md: "vs $100 to build it yourself" en líneas 151 (bloque "### Single Sign-On", tras el total estimado) y 254 (bloque "### Directory Sync"). Verificado con `grep -n 'vs \$100 to build'` sobre la fuente del 11-05: exactamente dos coincidencias. Fuentes del 11-04: 150 y 253. Fuentes del 11-03: 83 y 131. Fuente del 10-31: 195 (única). Fuentes del 11-01 y del 11-02: cero coincidencias para "vs .100" y "build it yourself" (verificado por `grep -i`).
