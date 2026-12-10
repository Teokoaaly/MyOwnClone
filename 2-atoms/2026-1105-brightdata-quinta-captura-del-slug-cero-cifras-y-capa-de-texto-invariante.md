---
id: 2026-1105-brightdata-quinta-captura-del-slug-cero-cifras-y-capa-de-texto-invariante
type: atom
certainty: solid
sources: [sources/2026-11-05-brightdata-pricing.md]
links: ["[[2026-1101-brightdata-el-hub-de-precios-no-publica-ninguna-cifra]]", "[[2026-1104-brightdata-cuarta-captura-del-slug-identica-byte-a-byte-a-la-del-11-01]]", "[[2026-1105-brightdata-el-render-alterna-y-el-estado-degradado-ya-no-es-el-mayoritario]]", "[[2026-1104-brightdata-siete-de-las-ocho-subpaginas-de-precio-nunca-se-han-capturado]]"]
---

## Claim
La captura del **2026-11-05** es la **quinta del slug** `brightdata.com/pricing` (10-31, 11-01, 11-02, 11-04, 11-05) y **no aporta ninguna cifra nueva**: repite las mismas ocho fichas de producto, los mismos ocho enlaces "See Pricing" y los mismos dos únicos números de la página — **"400M+ monthly Residential IPs"** y el titular **"Trusted by 50,000+ customers worldwide"** — sin un solo precio, umbral, mínimo o unidad de cobro. La **capa de texto es invariante en los cuatro renders con cuerpo**: eliminadas las líneas de imagen, el cuerpo del 11-05 es idéntico al del 11-01 y al del 11-04 (mismo md5 de texto: `854f8b4f2f0c5501b9a09dddd88c901c`) y al del 11-02 salvo las tres líneas de `cdn.userway.org`. El `word_count` declarado es **743** y el cuerpo tiene **743** palabras reales, exacto como en el 11-01 y el 11-04; solo el 11-02 declaraba 750 (750 reales).

## Why It Matters
Confirma por **quinta vez** el átomo que dice que el hub no publica cifras ([[2026-1101-brightdata-el-hub-de-precios-no-publica-ninguna-cifra]]) y, sobre todo, afina lo que sí puede afirmarse con precisión: **la variabilidad de la serie es íntegramente de imagen**. Cinco capturas, tres rutas de extracción distintas (texto plano el 10-31; markdown con SVG vacío el 11-01 y el 11-04; markdown con URLs reales el 11-02 y el 11-05) y **un solo texto**.
Eso consolida la decisión operativa de [[2026-1104-brightdata-siete-de-las-ocho-subpaginas-de-precio-nunca-se-han-capturado]]: el coste de mantener este slug en la lista de lectura es **una captura por noche para obtener un catálogo idéntico y cero filas cotizables**, mientras las cifras —$4/GB PAYG, el compromiso de $499, la escalera 141→798 GB— viven en la subpágina `/pricing/proxy-network`, la única de las ocho subpáginas que se ha capturado alguna vez. Un agregador que quiera filas de Bright Data debe **rotar por subpágina, no por slug**.
Y hay una confirmación técnica que cierra la discusión sobre `word_count`: en esta serie el metadato **es fiable siempre que la captura sea de la ruta markdown** (743→743, 750→750, 743→743), y solo falla en la ruta texto plano del 10-31 (3.892 declaradas, 343 reales). Eso lo convierte, en este slug, en un **detector de ruta de captura**, no en una métrica de cobertura — el mismo uso que ya se le daba en otro proveedor.

## Nota de verificación
Verificado con `diff` y `md5sum` sobre los cinco ficheros del slug. Recuentos del 11-05: `See Pricing](https` = **8**, `youtube.com/embed/` = **21**, `media.brightdata.com` = **55**, `data:image/svg+xml` = **0**. md5 de cuerpo sin líneas de imagen: 11-01 y 11-04 `854f8b4f2f0c5501b9a09dddd88c901c`, 11-05 `454c9edf4534982aaf5dfa8fd0d6e66b`, 11-02 `1957226722654d4d498d709b4410211b` (difiere solo por las tres líneas de userway). La captura **no** publica: ningún precio, umbral, mínimo ni unidad de cobro; ni qué parte de las ocho fichas es autoservicio y qué parte es "contact sales".
