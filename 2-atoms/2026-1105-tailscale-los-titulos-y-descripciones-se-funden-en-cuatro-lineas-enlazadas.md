---
id: 2026-1105-tailscale-los-titulos-y-descripciones-se-funden-en-cuatro-lineas-enlazadas
type: atom
certainty: solid
sources: [sources/2026-11-05-tailscale-docs.md]
links: ["[[2026-1104-tailscale-el-render-del-11-04-resalta-los-titulos-en-negrita]]", "[[2026-1101-tailscale-kb-captura-26-lineas-utiles-y-340-de-navegacion-duplicada]]", "[[2026-1105-tailscale-los-18-enlaces-del-indice-pasan-a-urls-absolutas]]"]
---

## Claim
En el render del 2026-11-05 el índice de la KB cambia de estructura: cada entrada pasa de **dos elementos separados** (enlace de título + descripción como texto suelto) a **un único enlace multilínea** donde título y descripción están fundidos dentro del texto del enlace, con saltos de línea forzada (`\`) y una línea en blanco entre ellos: `[**What is Tailscale?** \\ \\n \\ Get a brief introduction to Tailscale.](https://tailscale.com/docs/concepts/what-is-tailscale)`. El efecto agregado es que las 18 entradas del índice **ya no ocupan 18 líneas**: se concentran en **cuatro líneas gigantes**, una por sección (5 entradas en "Get Started", 3 en "Manage your tailnet", 6 en "Expand your tailnet", 4 en "Resources and reference"), y las 74 líneas del fichero pasan a ser la forma "expandida" de esas cuatro. La captura también recupera el cromo de navegación ausente en el 11-04: `### Documentation` y `Close navigation` antes del `# Docs`, y una imagen `![Project Logo](https://cdn.brandfetch.io/tailscale.com/fallback/lettermark/theme/dark/h/256/w/256/icon?c=1bfwsmEH20zzEfSNTed)` al final.

## Why It Matters
Cambia la **unidad de conteo** con la que el corpus mide esta página, y eso obliga a revisar los conteos heredados. El átomo [[2026-1101-tailscale-kb-captura-26-lineas-utiles-y-340-de-navegacion-duplicada]] habla de "26 líneas de índice" y [[2026-1104-tailscale-el-render-del-11-04-resalta-los-titulos-en-negrita]] cuenta "las 18 líneas de título en negrita": en el render del 11-05 el recuento de líneas deja de ser válido (18 entradas → 4 líneas) mientras que el recuento de títulos en negrita sigue dando 18, porque el marcador `[**` se conserva. Conclusión de método: para contar entradas hay que contar **ocurrencias de patrón de enlace**, no líneas; y para el eje tipográfico, la negrita sigue siendo un eje **binario** (0 frente a 18) que esta captura confirma con el valor alto. La aparición simultánea de "Close navigation" y del logo de Brandfetch con hash de contenido (`?c=1bfwsmEH20zzEfSNTed`) confirma que el 11-05 pertenece a la familia de render "con navegación", la misma del 11-01 y del 11-03, y no a la familia "índice limpio" del 11-02/11-04 — pero a diferencia del 11-01, el 11-05 no duplica la navegación: son 74 líneas, no 630. Es decir, aparece un **tercer modo conocido**: navegación presente pero no duplicada.

## [FRICTION]
> [[2026-1101-tailscale-kb-captura-26-lineas-utiles-y-340-de-navegacion-duplicada]] afirma que el cuerpo documental útil de la KB son "**26 líneas de índice del knowledge base**" y que en la captura del 11-01 "~340 de sus 630 líneas son navegación duplicada".
> Este átomo presiona esa creencia porque el 11-05 no tiene ni 26 líneas de índice (las 18 entradas caben en 4 líneas) ni navegación duplicada (74 líneas en total, sin bloques repetidos): la noción de "líneas" como unidad estable del índice ya no vale para el corpus, y la duplicación de navegación no es un rasgo del 11-01 sino del modo de render que produce el fichero completo.
> Marcado para juicio humano, no auto-resuelto.
