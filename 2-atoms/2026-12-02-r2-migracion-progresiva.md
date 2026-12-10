---
id: 2026-12-02-r2-migracion-progresiva
type: atom
certainty: solid
sources: [sources/2026-12-02-cloudflare-products-r2.md]
links: ["[[2026-1101-r2-migracion-progresiva-legacy]]", "[[2026-1104-r2-tabla-de-precios-sin-cambios-en-cuarta-captura-del-slug]]"]
---

## Claim
R2 permite migración progresiva: puede sentarse frente al proveedor legacy de almacenamiento de objetos y copiar objetos progresivamente según se solicitan, complejizando la gestión de migración de datos.

## Why It Matters
Esta característica permite cambiar a R2 sin tener que gestionar una migración a gran escala de una sola vez. Los datos se copian bajo petición (lazy copy), reduciendo la complejidad operativa y el tiempo de inactividad durante la transición.

## [FRICTION]
> La captura 2026-12-02-cloudflare-products-r2.md describe R2 como capaz de "sit in front of your legacy object storage provider and progressively copy objects as they are requested." Esto es consistente con capturaciones previas como 2026-1104-r2-tabla-de-precios-sin-cambios-en-cuarta-captura-del-slug.md que también describe el mismo patrón de migración progresiva, confirmando que esta funcionalidad está operativa y documentada en múltiples ocasiones.
