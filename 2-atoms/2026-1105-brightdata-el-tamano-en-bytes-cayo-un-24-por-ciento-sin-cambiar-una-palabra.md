---
id: 2026-1105-brightdata-el-tamano-en-bytes-cayo-un-24-por-ciento-sin-cambiar-una-palabra
type: atom
certainty: solid
sources: [sources/2026-11-05-brightdata-pricing.md]
links: ["[[2026-1105-brightdata-el-render-alterna-y-el-estado-degradado-ya-no-es-el-mayoritario]]", "[[2026-1104-brightdata-cuarta-captura-del-slug-identica-byte-a-byte-a-la-del-11-01]]", "[[2026-1104-deepgram-el-word-count-del-frontmatter-no-es-fiable-como-metrica-de-cobertura]]"]
---

## Claim
Entre la captura del 2026-11-04 y la del 2026-11-05 del slug `brightdata.com/pricing` el **tamaño del fichero cae de 11.724 a 8.922 bytes (−2.802 bytes, −23,9 %)** y el número de líneas sube de 370 a 372, mientras que **el texto no cambia ni en una palabra**: ambas capturas declaran `word_count: 743` y ambas tienen 743 palabras reales, y el `diff` de sus cuerpos, excluyendo las líneas de imagen, solo muestra las 55 líneas de imagen sustituidas. La causa es la serialización: el SVG inline vacío (`data:image/svg+xml,…%3Csvg … viewBox='0 0 190 30'…`) ocupa decenas de caracteres por logo, mientras que la URL real (`https://media.brightdata.com/2025/07/logo_cdnlogo.svg`) ocupa menos. El caso extremo es el bloque de testimonios, donde **21 imágenes** pasan de `viewBox='0 0 769 438'` en SVG inline a URL `.jpg` y `.svg`.

## Why It Matters
Es la medida más limpia que tiene el vault de por qué **el tamaño en bytes de una captura no es una métrica de contenido**. Dos ficheros del mismo día que difieren casi un cuarto de su tamaño pueden tener exactamente el mismo texto, y la diferencia la produce el modo en que el serializador escribió las imágenes. Cualquier pipeline que use `wc -c` como proxy de "cuánto contenido cambió" —o que genere una alerta de "la página se ha encogido un 24 %"— produciría un **falso positivo de retracción de contenido** y, peor, se lo atribuiría a Bright Data.
La regla que sale de esto es la generalización de lo ya medido en otro slug ([[2026-1104-deepgram-el-word-count-del-frontmatter-no-es-fiable-como-metrica-de-cobertura]]): **ni los bytes ni el `word_count` miden el contenido de una página**; lo que miden es la ruta de captura. En esta serie se puede cuantificar exactamente: la diferencia de bytes entre 11-04 y 11-05 es **−2.802**, y el `diff` acotado a las 55 líneas de imagen explica la totalidad de esa diferencia, sin dejar residuo.
Y para la comparación entre proveedores hay un aviso adicional: si un agregador normaliza "precio por página" o "densidad de contenido" por bytes, va a comparar la serialización del extractor y no la oferta del proveedor.

## Nota de verificación
Verificado con `diff` literal y `wc -c` sobre `sources/2026-11-04-brightdata-pricing.md` y `sources/2026-11-05-brightdata-pricing.md`: 11.724 vs 8.922 bytes, 370 vs 372 líneas, `word_count: 743` declarado en ambos, 743 palabras reales en ambos (`tail -n +7 | wc -w`). El `diff` de los cuerpos filtrando las líneas de imagen (`grep -vE '^\[!*\['`) no devuelve ninguna diferencia de texto. md5 de fichero: 11-04 `39c133b1ddac6c4cc947a8dd004f51c7`, 11-05 `c0ee8474007ce5ba26af7626c3ac6671`. La captura **no** publica: ninguna cifra de precio ni tamaño de página real del sitio.
