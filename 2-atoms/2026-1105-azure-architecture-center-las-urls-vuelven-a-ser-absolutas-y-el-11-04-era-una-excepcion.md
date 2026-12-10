---
id: 2026-1105-azure-architecture-center-las-urls-vuelven-a-ser-absolutas-y-el-11-04-era-una-excepcion
type: atom
certainty: solid
sources: [sources/2026-11-05-azure-architecture-center.md]
links: ["[[2026-1104-azure-architecture-center-la-captura-renderiza-urls-relativas-y-no-absolutas]]", "[[2026-1104-azure-architecture-center-cuarta-captura-identica-a-la-del-11-02]]", "[[2026-1105-azure-architecture-center-tercer-modo-de-render-cuerpo-completo-sin-navegacion]]", "[[2026-1105-azure-architecture-center-get-started-vuelve-con-cuatro-tarjetas-en-url-absoluta]]"]
---

## Claim
La captura del **2026-11-05** renderiza **los 41 enlaces markdown en URL absoluta** (0 relativos): **27** son enlaces de contenido (`https://learn.microsoft.com/en-us/...`, uno de ellos el "Read in English" de la línea de tabla de contenidos), **14** son iconos (`https://learn.microsoft.com/en-us/media/...`, 6 únicos) — 27 + 14 = 41. El conjunto de **23 URLs únicas bajo `/en-us/azure/architecture/`** (contando la raíz `…/azure/architecture/`) es **idéntico al de la captura del 11-01** (26 en el 11-01, pero 3 de ellas —`/#main`, `/#` e `/icons/`— pertenecen a la navegación del sitio, ausente en el 11-05). El 11-05 **no** renderiza ni una sola ruta relativa, al contrario que el 11-02 y el 11-04, que sí las traían.

## Why It Matters
Deja clara la regla de citación de href del center: **la forma del enlace depende del modo de render, no de la página**. Los destinos son siempre los mismos; lo único que cambia es si el extractor conserva el `href` absoluto o lo abstrae a ruta. En consecuencia, para el vault, la forma de href **no es un dato del catálogo** y no debe usarse para fechar ni para comparar versiones del site: hay que normalizar a URL absoluta antes de comparar dos capturas. Y como el 11-05 no trae navegación, sus 23 URLs de arquitectura son un **conjunto cerrado y limpio del catálogo**: es la mejor evidencia disponible en el vault para el inventario de URLs del center sin ruido de chrome (ver [[2026-1105-azure-architecture-center-tercer-modo-de-render-cuerpo-completo-sin-navegacion]]).

## [FRICTION]
> [[2026-1104-azure-architecture-center-la-captura-renderiza-urls-relativas-y-no-absolutas]] establece, como regla general para el slug, que el cuerpo capturado "conserva los 15 enlaces de las 5 áreas de diseño en forma **relativa**, no absoluta", y de ahí extrae la consecuencia de que "hay que declarar **qué forma se está usando**" al citar rutas del center.
> La captura del **11-05 rompe la correlación**: no es "completo con navegación" (11-01) ni "delgado" (11-02/11-04), sino un tercer modo — cuerpo completo **sin navegación** — y en él **todos** los enlaces son absolutos. Es decir, la forma relativa **no es propia del modo reducido**: hay un modo reducido sin navegación que conserva las URL absolutas, y hay un modo reducido con navegación que las pierde.
> Lo que el átomo viejo afirma sobre el fichero del 11-04 sigue siendo literalmente cierto; lo que queda obsoleto es su **regla de inferencia** —no se puede deducir la forma del href del tamaño de la captura, ni usar "relativas" como marcador del modo delgado. Marcado para juicio humano, no auto-resuelto.

## Nota de verificación
`grep -o '](https://[^)]*)'` → 41 en el 11-05, todos absolutos; `grep -o '](\([^h][^)]*\))'` → 0. Comparación de conjuntos: 23 URLs bajo `/en-us/azure/architecture/` comunes entre 11-01 y 11-05; solo en el 11-01 quedan `/#main`, `/#` y `/icons/`. Los iconos: 14 ocurrencias en el 11-05 (4 × `get-started-card-icon-orange.svg` + `i_design` + `i_architecture` ×5 + `i_best-practices` ×2 + `i_overview` ×2 + `i_get-started`), con las **mismas 14** en el 11-01.
