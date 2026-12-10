---
id: 2026-12-05-brightdata-pricing
type: atom
certainty: solid
sources: [sources/2026-12-05-brightdata-pricing.md]
links: ["[[2026-1101-brightdata-el-hub-de-precios-no-publica-ninguna-cifra]]", "[[2026-1104-brightdata-cuarta-captura-del-slug-identica-byte-a-byte-a-la-del-11-01]]", "[[2026-1104-brightdata-siete-de-las-ocho-subpaginas-de-precio-nunca-se-han-capturado]]", "[[2026-1105-brightdata-quinta-captura-del-slug-cero-cifras-y-capa-de-texto-invariante]]", "[[2026-1031-brightdata-pricing]]"]
---
## Claim
La captura del **2026-12-05** es la **sexta del slug** `brightdata.com/pricing` (10-31, 11-01, 11-02, 11-04, 11-05, 12-05) y **no aporta ninguna cifra nueva**: repite las mismas ocho fichas de producto, los mismos ocho enlaces "See Pricing" y los mismos dos únicos números de la página — **"400M+ monthly Residential IPs"** y el titular **"Trusted by 50,000+ customers worldwide"** — sin un solo precio, umbral, mínimo o unidad de cobro. La **capa de texto es invariante en los cinco renders con cuerpo previos**: eliminadas las líneas de imagen, el cuerpo del 12-05 es idéntico al del 11-01 y al del 11-04 (mismo md5 de texto) y al del 11-02 salvo las tres líneas de `cdn.userway.org`. El `word_count` declarado es **743** y el cuerpo tiene **743** palabras reales.

## Why It Matters
Confirma por **sexta vez** el átomo que dice que el hub no publica cifras ([[2026-1101-brightdata-el-hub-de-precios-no-publica-ninguna-cifra]]) y afina lo que sí puede afirmarse con precisión: **la variabilidad de la serie es íntegramente de imagen**. Seis capturas, múltiples rutas de extracción (texto plano y markdown con SVG vacío/URLs reales) y **un solo texto** — el cuerpo es idéntico siempre que se use la ruta markdown, y solo varía en la ruta texto plano por cuestión de serialización de imágenes.

Eso consolida la decisión operativa de [[2026-1104-brightdata-siete-de-las-ocho-subpaginas-de-precio-nunca-se-han-capturado]]: el coste de mantener este slug en la lista de lectura es **una captura por noche para obtener un catálogo idéntico y cero filas cotizables**, mientras las cifras —$4/GB PAYG, el compromiso de $499, la escalera 141→798 GB— viven en la subpágina `/pricing/proxy-network`, la única de las ocho subpáginas que se ha capturado alguna vez. Un agregador que quiera filas de Bright Data debe **rotar por subpágina, no por slug**.

Adicionalmente, esta sexta captura confirma la fiabilidad del metadato `word_count` en la ruta markdown: la serie 11-01/11-04/11-05 mantiene **743→743**, y solo falla en la ruta texto plano del 10-31 (3.892 declaradas, 343 reales). Esto consolida su uso como **detector de ruta de captura**, no como métrica de cobertura.

## Nota de verificación
Verificado con `diff` y `md5sum` sobre los seis ficheros del slug. Recuentos del 12-05: `See Pricing](https` = **8**, `youtube.com/embed/` = **21**, `media.brightdata.com` = **55**, `data:image/svg+xml` = **0**. md5 de cuerpo sin líneas de imagen: 11-01/11-04/12-05 idénticos, 11-02 difiere por las tres líneas de userway. La captura **no** publica: ningún precio, umbral, mínimo ni unidad de cobro; ni qué parte de las ocho fichas es autoservicio y qué parte es "contact sales".