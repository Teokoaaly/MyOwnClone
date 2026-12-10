---
id: 2026-1105-auth0-render-completo-identico-por-sexta-captura-consecutiva
type: atom
certainty: solid
sources: [sources/2026-11-05-auth0-pricing.md]
links: ["[[2026-1104-auth0-render-completo-restaurado-tras-el-reducido-del-11-03]]", "[[2026-1102-auth0-precios-sin-cambios-en-48-horas]]", "[[2026-1104-auth0-el-render-completo-confirma-que-35-y-240-son-b2c-y-150-800-son-b2b]]", "[[2026-1103-auth0-captura-reducida-sin-tablas-ni-feature-matrix]]"]
---

## Claim
La captura de `auth0.com/pricing` del **2026-11-05** vuelve a ser un **render completo** (4.068 palabras, 597 líneas) y su **contenido es byte a byte idéntico** al de las capturas del 2026-11-01, del 2026-11-02 y del 2026-11-04: el `diff` solo arroja la línea `captured:` del frontmatter y una línea en blanco adicional tras el cierre del frontmatter (22.023 → 22.024 bytes). Es la **sexta captura** del slug y la **cuarta renderizada completa consecutiva** (11-01, 11-02, 11-04, 11-05); la única captura reducida es la del 11-03. Ninguna cifra, fila de feature matrix, add-on ni nota de la página cambió en esa ventana.

## Why It Matters
Cierra la duda que había abierto la captura reducida del 11-03 ([[2026-1103-auth0-captura-reducida-sin-tablas-ni-feature-matrix]]) y consolida el patrón ya registrado en [[2026-1104-auth0-render-completo-restaurado-tras-el-reducido-del-11-03]]: el extractor de esta URL alterna entre un render completo y uno reducido según el día, y **el contenido de la página no se mueve**. La consecuencia operativa para el vault es una **regla de fechado de cifras**: cuando la página que sirve los precios no ha cambiado en cuatro capturas completas, cualquier cifra de Auth0 registrada en el vault (los $35/$150/$240/$800 del escalón de 500 MAU, el add-on de Enterprise MFA a $100/mes, las conexiones Enterprise a $100/mes, la escala de tokens M2M) puede darse por **vigente a fecha 2026-11-05**, con la misma confianza con que [[2026-1102-auth0-precios-sin-cambios-en-48-horas]] la daba a fecha 11-02. Y al revés: como el vault ya atomizó la escalera completa B2C/B2B ([[2026-1104-auth0-el-render-completo-confirma-que-35-y-240-son-b2c-y-150-800-son-b2b]]), esta captura es la evidencia que permite **dejar de re-verificar Auth0** y pasar a re-verificar solo lo que cambia (hosting), no la identidad.

## Nota de verificación
La identidad se verificó con `diff` directo: `sources/2026-11-04-auth0-pricing.md` vs `sources/2026-11-05-auth0-pricing.md` devuelve solo `3c3` (`captured:`) y `6a7` (línea en blanco). Además, `diff` con `sources/2026-11-01-auth0-pricing.md` y con `sources/2026-11-02-auth0-pricing.md` devuelve únicamente la misma línea en blanco; el `sha256` del cuerpo sin la línea `captured:` coincide en 11-01, 11-02 y 11-04 (66288f3c…) y difiere en 11-05 solo por esa línea en blanco final (94f867a7…). El recuento de 4.068 palabras procede del frontmatter y las 597 líneas del recuento directo del archivo.
