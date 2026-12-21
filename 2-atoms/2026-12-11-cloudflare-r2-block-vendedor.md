---
id: 2026-12-11-cloudflare-r2-block-vendedor
type: atom
certainty: tentative
sources: [sources/2026-12-11-cloudflare-products-r2.md]
links: ["[[2026-12-11-cloudflare-r2-migracion-progresiva]]", "[[2026-12-11-cloudflare-r2-api-workers]]"]
---

## Claim
R2 ayuda a romper el bloqueo de proveedor para storage de objetos: al no tener costos de egresos y ofrecer API compatible con S3, los datos pueden migrarse o leerse desde proveedores distintos a Cloudflare sin penalización económica.

## Why It Matters
El vault actualmente depende de múltiples proveedores para diferentes capas de la pila. R2 elimina el bloqueo de proveedor para el storage de objetos: al no tener costos de egresos y ofrecer API compatible con S3, los datos pueden migrirse o leerse desde proveedores distintos a Cloudflare sin penalización económica. Esto es especialmente relevante para flujos de trabajo de IA y ML donde los datasets y artifacts necesitan ser accesibles de proveedores múltiples para elegir las mejores herramientas y precios sin ser atrapado por costos de transferencia.

## [FRICTION]
Ningún conflicto identificado. Esta afirmación se refuerza mutuamente con la migración progresiva y la API nativa de Workers: la ausencia de egresos + API S3-compatible + integración nativa crean collectively una ruta de escape viable del vendor lock-in para storage.