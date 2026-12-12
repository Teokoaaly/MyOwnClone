---
id: 2026-12-10-r2-migracion-progresiva
type: atom
certainty: solid
sources: [sources/2026-12-10-cloudflare-r2.md]
links: ["[[2026-12-01-r2-migracion-progresiva]]", "[[2026-12-06-r2-migracion-progresiva-y-datacatalog]]"]
---

## Claim
R2 permite migración progresiva: puede situarse frente a un proveedor de almacenamiento legacy y copiar objetos progressively a medida que son solicitados, lo que complejiza la gestión de migración a gran escala.

## Why It Matters
Este enfoque "lazy migration" reduce el riesgo y el costo operativo de cambiar de proveedor. Los equipos pueden comenzar usando R2 para nuevos datos mientras gradualmente migran los existentes, validando el modelo en producción sin interrupciones forzadas. La complejidad de la migración se traslada del momento inicial al flujo de trabajo continuo.

## [FRICTION]
> Ninguna fricción detectada: el patrón de migración progresiva es consistente con implementaciones reales y no contradice modelos de migración "all-at-once" documentados en otras evaluaciones de proveedores.