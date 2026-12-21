---
id: 2026-12-13-cloudflare-r2-lock-in
type: atom
certainty: solid
sources: [0-raw/archive/2026-12-13-cloudflare-r2.md]
links: ["[[2026-11-07-r2-rompe-bloqueo-vendedor]]", "[[2026-12-08-r2-ia-datasets]]"]
---

## Claim
R2 ayuda a romper el bloqueo de proveedor para el almacenamiento de objetos: al no tener costos de egreso y ofrecer API compatible con S3, los datos pueden migrarse o leerse desde proveedores distintos a Cloudflare sin penalización económica.

## Why It Matters
El vault actualmente depende de múltiples proveedores para diferentes capas de la pila. R2 elimina el bloqueo de proveedor para el almacenamiento de objetos: al no tener costos de egreso y ofrecer API compatible con S3, los datos pueden migrarse o leerse desde proveedores distintos a Cloudflare sin penalización económica. Esto es especialmente relevante para flujos de trabajo de IA y ML donde los datasets y artifacts necesitan ser accesibles de proveedores múltiples para elegir las mejores herramientas y precios sin ser atrapado por costos de transferencia.

## [FRICTION]
> [[2026-11-07-r2-rompe-bloqueo-vendedor]] afirma que "R2 elimina el bloqueo de proveedor para el almacenamiento de objetos: al no tener costos de egreso y ofrecer API compatible con S3, los datos pueden migrarse o leerse desde proveedores distintos a Cloudflare sin penalización económica". Esta nota presiona esa creencia desde el lado de la multi-cloud: la captura del 2026-12-13 confirma y refuerza que R2 mantiene su posición como opción favorable para cargas de trabajo de IA donde el egreso sería el rubro de gasto dominante. Ambas pueden ser completamente ciertas: la ausencia de costos de egreso y la API S3-compatible son características que permiten literalmente multi-proveedor para storage. No hay conflicto real aquí; ambas afirmaciones se refuerzan mutuamente a través del tiempo.