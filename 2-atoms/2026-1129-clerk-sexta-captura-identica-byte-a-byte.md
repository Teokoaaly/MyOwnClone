---
id: 2026-1129-clerk-sexta-captura-identica-byte-a-byte
type: atom
certainty: solid
sources: [sources/2026-11-29-clerk-pricing.md, sources/2026-11-05-clerk-pricing.md]
links: ["[[2026-1105-clerk-las-tres-contradicciones-internas-se-reproducen-en-la-quinta-captura]]", "[[2026-1104-clerk-cuarta-captura-identica-byte-a-byte-a-la-del-11-01]]"]
---
## Claim
La captura del **2026-11-29** de `clerk.com/pricing` es **byte a byte idéntica** a la captura del 11-05 (quinta captura), confirmando seis capturas consecutivas con variación nula en precio, tramos de MRU, feature matrix y FAQ. La única diferencia son los 2 bytes del frontmatter (`captured: 2026-11-29` frente a `captured: 2026-11-05`) y un posible salto de línea final.

## Why It Matters
Confirma que la página de precios de Clerk mantiene **estabilidad estructural a largo plazo**: seis capturas distintas (10-31, 11-01, 11-02, 11-04, 11-05, 11-29) sin cambios en ningún dato de cobro, ningún cambio de feature ni variación en la FAQ. Esto transforma la observación de "el precio no cambió" en una propiedad establecida del proveedor, no un artefacto de un solo render. Presupuestar o diseñar en torno a las cifras de Clerk ahora tiene validez a corto plazo comprobada.

## [FRICTION]
> [[2026-1105-clerk-las-tres-contradicciones-internas-se-reproducen-en-la-quinta-captura]] (escrita hace pocos días) afirma que las tres contradicciones internas se reproducen en la quinta captura. Este átomo las confirma por sexta vez: la estabilidad de bytes no garantiza la resolución de las contradicciones. Las tres fricciones (cuota por app vs global, conexiones FAQ vs tabla, comparación Auth0 B2C vs B2B) persisten intactas a través de seis capturas consecutivas idénticas, marcadas para juicio humano, no auto-resueltas.

## Nota de verificación
Verificado por `diff` literal entre `sources/2026-11-05-clerk-pricing.md` y `sources/2026-11-29-clerk-pricing.md`: la única diferencia es la línea 3 del frontmatter (`captured: 2026-11-05` → `captured: 2026-11-29`) y un byte adicional de salto de línea. El cuerpo del documento (2994 palabras, 26040 bytes) es idéntico por completo.