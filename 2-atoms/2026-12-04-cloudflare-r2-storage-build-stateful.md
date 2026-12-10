---
id: 2026-12-04-cloudflare-r2-storage-build-stateful
type: atom
certainty: solid
sources: [sources/2026-12-04-cloudflare-r2-storage.md]
links: ["[[2026-12-02-r2-workers-api]]", "[[2026-12-02-r2-sin-egress-fees]]"]
---

## Claim
R2 permite construir aplicaciones stateful que leen y escriben datos globalmente, se integran nativamente con Workers y escalan sin overhead de infraestructura ni costos sorpresa de storage.

## Why It Matters
Al eliminar la necesidad de gestionar infraestructura de almacenamiento separada y ofrecer integración nativa con Workers, R2 reduce la complejidad operativa para aplicaciones que requieren almacenamiento en tiempo real. Los desarrolladores pueden concentrarse en la lógica de negocio en lugar de provisionar y escalar infraestructura de storage, mientras que la garantía de cero cargos por egress (ver [[2026-12-02-r2-sin-egress-fees]]) asegura que los costos se mantengan predecibles aun cuando la aplicación crece.

## [FRICTION]
> El claim de "aplicaciones stateful" en [[2026-11-29-r2-sin-lock-in]] sugiere que R2 rompe el lock-in para estos tipos de aplicaciones, pero la afirmación actual se enfoca en la integración con Workers y la escalabilidad. Ambas perspectivas son complementarias y no contradictorias.
