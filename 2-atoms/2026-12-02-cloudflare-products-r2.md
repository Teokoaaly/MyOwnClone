---
id: 2026-12-02-cloudflare-products-r2
type: atom
certainty: solid
sources: [raw/articles/2026-12-02-cloudflare-products-r2.md]
links: ["[[2026-1104-r2-tabla-de-precios-sin-cambios-en-cuarta-captura-del-slug]]", "\"[[2026-1031-cloudflare-r2-storage]]\""]
---
## Claim
La página de producto de Cloudflare R2 presenta su tabla de precios como **'Object storage without egress fees'**, ofreciendo almacenamiento Standard a $0.015/GB-month con 10 GB free, y almacenamiento Infrequent Access a $0.01/GB-month con una capa adicional de **Data Retrieval a $0.01/GB** — lo que crea una contradicción con el mensaje de 'egress-free' al cobrar por lectura de objetos en la capa IA.

## Why It Matters
La fricción principal es que el titular de valor promocional («sin cargos por egreso») y la tabla de precios tienen alcance diferente: el cargo cero se aplica a transferencias de salida (egress), mientras que la capa Infrequent Access cobra $0.01/GB por cada recuperación de datos. Esto significa que R2 puede anunciarse como 'egress-free' mientras los usuarios que acceden frecuentemente a datos en la capa IA sí pagan por GB leído, al mismo precio que la recuperación de B2. Para cargas de trabajo con lecturas frecuentes, el ahorro de $0.005/GB-month en IA se compensa con $0.01 por cada lectura, haciendo que Standard sea más económico salvo que los objetos permanezcan más de 2 meses sin acceso.

## [FRICTION]
> [[2026-1031-r2-egress-cero-contrasta-con-egress-de-workers]] afirma sin matización que "R2 elimina el coste de egreso por completo" frente a B2. La captura actual muestra que la página vende R2 con esa misma frase en el titular y la tabla simultáneamente **y** publica un cargo de $0.01/GB por Data Retrieval en la capa Infrequent Access. Ambas no pueden ser completamente correctas: o "egreso cero" se refiere exclusivamente a transferencias de salida de API (y entonces el titular es correcto pero incompleto), o incluye lectura de objetos almacenados (y entonces hay una línea de coste por GB que el titular oculta). Marcado para juicio humano, no auto-resuelto. La estabilidad del mensaje en esta sexta captura (después de 5 capturas previas consistentes) confirma que la ambigüedad es intencional en el origen, no un artefacto de render.