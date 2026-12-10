---
id: 2026-12-08-backblaze-b2-rendimiento
type: atom
certainty: solid
sources: [sources/2026-12-08-backblaze-cloud-storage-pricing.md]
links: ["[[2026-12-08-backblaze-b2-overdrive]]", "[[2026-12-08-backblaze-b2-fundamentos]]"]
---

## Claim

Backblaze construyó alta performance con bajo coste mediante tres principios: **Specialized focus** — enfocarse en casos de uso principales confiables en lugar de "bells and whistles" para necesidades outliers; **Innovative design** — innovar en hardware commodity con software inteligente para high performance sin high cost; **Scaled infrastructure** — planear, comprar, code y operar own storage cloud para cost efficiencies at exabyte scale.

## Why It Matters

Estos tres principios explican por qué B2 puede ofrecer $6.95/TB/mo mientras que los hiperescaladores cobran significativamente más. Specialized focus significa que B2 no intenta ser todo para todo gente — los tres casos principales (active archiving, backup, application storage) son los que optimiza, y los workloads outliers deben buscar complementos o proveedores especializados. Innovative design en commodity hardware con software inteligente es el diferenciador real: el software y el modelo de operación, no el hardware propietario, son lo que hace posible el low cost a alta performance. Scaled infrastructure a exabyte scale significa que las economías de escala propias de operar millones de discos en clusters propios reducen el costo por GB por debajo de lo que es viable para cualquier proveedor que noposea su propio hardware a esta escala. Juntos, estos tres principios forman el "moat" de B2: no es el hardware en sí, es la combinación de enfoque, software y operación a escala lo que crea la propuesta de valor.

## [FRICTION]

> Algunos competidores argumentan que optimizar solo para casos de uso principales crea un "feature gap" para workloads outliers — workloads que requieren capacidades que B2 intentionally no incluye en su enfoque de tres pilares. B2's "Specialized focus" **no contradice** esa afirmación — admite explícitamente que B2 no está diseñado para todas las necesidades de almacenamiento posibles, y que los workloads outlier deben evaluar si B2's tres pilares cubren sus casos de uso o requieren servicios adicionales. Ambas pueden ser ciertas: B2 es optimizado para sus tres casos principales, y los workloads outliers pueden necesitar funcionalidades que B2 intentionally no provee. Ambas no pueden ser completamente correctas sin un juicio sobre qué tan importante es el gap de features para el caso de uso específico — depende del peso relativo de los casos principales vs outliers para cada organización. No auto-resuelto.

## 2026-12-08 — captura actualizada

La captura del 2026-12-08 **confirma los tres principios sin cambios**: Specialized focus ("Backblaze focuses on reliable, always-hot object storage for top use cases, not pricey bells and whistles for outlier needs"), Innovative design ("Backblaze innovated on commodity hardware with intelligent software for high performance without high cost") y Scaled infrastructure ("Backblaze plans, buys, codes, and operates our storage cloud for cost efficiencies at exabyte scale"). Todos aparecen en esta captura de 2.934 palabras, re-validando el modelo de tres pilares después de múltiples re-verificaciones a lo largo de varios meses de capturas.