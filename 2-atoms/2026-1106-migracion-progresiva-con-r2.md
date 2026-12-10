---
id: 2026-1106-migracion-progresiva-con-r2
type: atom
certainty: tentative
sources: [sources/2026-11-06-cloudflare-r2.md]
links: ["[[2026-1104-r2-tabla-de-precios-sin-cambios-en-cuarta-captura-del-slug]]", "[[2026-1031-cloudflare-r2-storage]]"]
---

## Claim
R2 puede sentarse frente a un proveedor de object storage legacy y progresivamente copiar objetos bajo demanda, simplificando la migración y reduciendo el riesgo de cambiar de proveedor de storage.

## Why It Matters
Reduce la complejidad y riesgo operacional de migrar storage, permite transicionar a R2 sin una migración masiva inicial y beneficiarse de cero fees de egreso inmediatamente. Los equipos pueden comenzar con R2 en front de su storage existente y escalar gradualmente, citando objetos a medida que son requestados, en lugar de enfrentar un "big bang" migration project.

## [FRICTION]
> [[2026-1104-r2-tabla-de-precios-sin-cambios-en-cuarta-captura-del-slug]] establece que los precios de R2 son estables a través de múltiples capturas consecutivas, lo que brinda seguridad para planificación de migración. Este átomo presiona la relación causa-efecto porque la estabilidad de precios no equivale automáticamente a un proceso de migración sin fricción: el vault puede tener capacidad operativa en múltiples proveedores pero la decisión de migrar aún depende de factores organizacionales no técnicos. Ambas afirmaciones —"los precios son estables" y "la migración es más sencilla con R2"— no pueden ser completamente correctas si se asume que la estabilidad de precios resuelve la resistencia organizacional al cambio, pero la captura del 11-06 aclara que el patrón progresivo reduce el riesgo técnico de migración, distinguiendo el costo de la decisión de re-architect from el riesgo técnico de mover datos. Marcado para juicio humano, no auto-resuelto.