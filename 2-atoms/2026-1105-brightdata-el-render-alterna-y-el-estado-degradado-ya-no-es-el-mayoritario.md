---
id: 2026-1105-brightdata-el-render-alterna-y-el-estado-degradado-ya-no-es-el-mayoritario
type: atom
certainty: solid
sources: [sources/2026-11-05-brightdata-pricing.md]
links: ["[[2026-1104-brightdata-el-render-de-imagenes-alterna-y-la-captura-pierde-los-doce-logos]]", "[[2026-1102-brightdata-doce-logos-de-clientes-enterprise-tras-los-50000]]", "[[2026-1104-brightdata-cuarta-captura-del-slug-identica-byte-a-byte-a-la-del-11-01]]", "[[2026-1105-brightdata-la-captura-reproduce-el-11-02-sin-las-tres-imagenes-de-userway]]"]
---

## Claim
La quinta captura de `brightdata.com/pricing` (2026-11-05, 372 líneas, 8.922 bytes, `word_count: 743` declarado) **vuelve al render con URLs de imagen reales**: **0 apariciones de `data:image/svg+xml` y 55 de `media.brightdata.com`**, con el conjunto de imágenes **idéntico byte a byte al de la captura del 2026-11-02** (verificado: el `diff` de las 55 URLs de imagen entre 11-02 y 11-05 no devuelve ninguna diferencia). Con esta captura la serie del slug queda en **cuatro renders con cuerpo** (11-01, 11-02, 11-04, 11-05) con el resultado **dos y dos**: dos capturas con SVG inline vacío (11-01 y 11-04) y dos con URLs reales (11-02 y 11-05). Es decir, **el estado degradado no es mayoritario: es la mitad**, y el ciclo es de periodo 2, no "2 de 3 degradados + 1 bueno".

## Why It Matters
La lectura operativa que este átomo corrige es la regla de reintento del pipeline. Con cuatro capturas con cuerpo el corpus dice que la lista de marcas de cliente es recuperable en **una de cada dos capturas**, no en "una de cada tres" — el doble de probabilidad de éxito por intento, y por tanto la diferencia entre "hay que reintentar" y "hay que reintentar y asumir que la mitad de los intentos se pierde".
La consecuencia más importante es de método: **el render alterna de forma determinista y el estado bueno se puede volver a pedir**. Un pipeline que solo conserve la última captura se quedará con la versión degradada una de cada dos veces, y un pipeline que reintente hasta obtener URLs de imagen tendrá éxito en el primer reintento la mitad de las veces. Eso hace que la captura de imágenes sea una **muestra que hay que repetir**, no un dato que haya que tolerar.
Y para el fondo del asunto: como el conjunto de las 55 URLs es idéntico al del 11-02, **la recuperación del 11-05 no es contenido nuevo sino disponibilidad recuperada** — la página no cambió, el serializador alternó. El texto, por su parte, no se movió ni un carácter: las ocho fichas, los ocho "See Pricing", los 21 `youtube.com/embed/`, el titular "Trusted by 50,000+ customers worldwide" y "400M+ monthly Residential IPs" son los mismos.

## [FRICTION]
> [[2026-1104-brightdata-el-render-de-imagenes-alterna-y-la-captura-pierde-los-doce-logos]] (escrita el 2026-11-04) afirma que "**el render degradado es el estado mayoritario (2 de 3 renders con cuerpo), no la excepción**", y su nota de verificación cuenta los renders con cuerpo como tres (11-01, 11-02, 11-04).
> Esta nota presiona esa lectura porque la captura del **2026-11-05 es un cuarto render con cuerpo**, y vuelve al render bueno: el recuento real queda **2 degradados / 2 buenos**, de modo que el "estado mayoritario" ya no existe y la formulación "2 de 3" queda desmentida por un dato que era verificable en cuanto se tomó la captura. Ambas no pueden ser completamente correctas: o el 11-05 no es un render con cuerpo del slug, o la regla de reintento "una de cada tres" es más pesimista de lo que la evidencia sostiene. Marcado para juicio humano, no auto-resuelto.
> Nota: el contenido sustantivo del átomo viejo —que la capa de imágenes es inestable y que el texto no lo es— queda **corroborado** por esta captura; lo que cambia es la aritmética de la regla de reintento. El átomo viejo no se modifica.

## Nota de verificación
Verificado con `diff sources/2026-11-04-brightdata-pricing.md sources/2026-11-05-brightdata-pricing.md`: las únicas diferencias son el frontmatter (`captured:`, `word_count:`), una línea en blanco y las 55 líneas de imagen (SVG inline vacío → URL real). Recuentos sobre el fichero del 11-05: `data:image/svg+xml` = **0**, `media.brightdata.com` = **55**, `youtube.com/embed/` = **21**, `See Pricing](https` = **8**, `cdn.userway.org` = **0**. md5: 11-01 `a363641c3c79335aa75cbb4e89bd822e`, 11-02 `8622809fd84d20517f350ea349a82d33`, 11-04 `39c133b1ddac6c4cc947a8dd004f51c7`, 11-05 `c0ee8474007ce5ba26af7626c3ac6671`, 10-31 `5ede26ee334a6ab6b785e7ada10e33f2`. La captura **no** publica: qué producto consume cada cliente, ni ninguna cifra de precio.
