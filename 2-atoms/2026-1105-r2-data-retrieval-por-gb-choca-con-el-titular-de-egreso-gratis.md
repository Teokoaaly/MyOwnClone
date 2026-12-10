---
id: 2026-1105-r2-data-retrieval-por-gb-choca-con-el-titular-de-egreso-gratis
type: atom
certainty: solid
sources: [sources/2026-11-05-cloudflare-r2-storage.md]
links: ["[[2026-1031-r2-egress-cero-contrasta-con-egress-de-workers]]", "[[2026-1031-r2-infrequent-access-cuesta-al-recuperar]]", "[[2026-1104-r2-testimonio-character-ai-multicloud-sin-egreso]]", "[[2026-1104-r2-tabla-de-precios-sin-cambios-en-cuarta-captura-del-slug]]"]
---

## Claim
La **quinta** captura de la página de producto de R2 reproduce una contradicción interna de la propia página: el titular y el texto de venta prometen egreso gratis de forma inequívoca y repetida —"**Sleep better — Don't wake up to a huge egress bill overnight: R2 doesn't charge for egress**"; "Store application data without egregious egress fees"; "R2 Pricing — Object storage without egress fees"; el catálogo de la plataforma etiqueta R2 como "**Egress-free storage**"— mientras la **misma tabla de precios** incluye una línea de cargo **por GB recuperado**: "Infrequent Access Data Retrieval — $0.01 / GB". Es decir, el producto que se vende como sin coste de salida tiene una capa de almacenamiento cuya lectura se factura por gigabyte.

## Why It Matters
Es la fricción más económica del corpus de R2 y hasta ahora no estaba formulada de esta manera: el coste real de "traer un objeto a R2" es un cargo por GB **equivalente en forma** al egreso que el titular niega, aunque se facture como Data Retrieval y no como egress, y solo en la capa Infrequent Access (Standard no tiene línea de Data Retrieval). La consecuencia aritmética ya calculada en [[2026-1031-r2-infrequent-access-cuesta-al-recuperar]] se vuelve la clave de lectura del titular: frente a Standard, la capa IA ahorra $0.005/GB-month pero cobra $0.01/GB en cada recuperación, de modo que **una única lectura de un objeto compensa el ahorro solo si lleva más de 2 meses almacenado**.

Para el objetivo de infraestructura barata del vault ([[2026-1031-r2-egress-cero-contrasta-con-egress-de-workers]]) la conclusión no cambia pero se endurece: el "egreso cero" de R2 es un hecho respecto a **S3 y B2** (que cobran $0.01/GB más allá de 3× el almacenamiento), no un hecho absoluto. El mismo razonamiento aplica al testimonio de Character.AI ([[2026-1104-r2-testimonio-character-ai-multicloud-sin-egreso]]): "store our training and production data in R2 for access by any cloud, **without egress fees**" no cubre la capa IA, y la página no dice cuál de las dos capas usa ese cliente.

## [FRICTION]
> [[2026-1031-r2-egress-cero-contrasta-con-egress-de-workers]] afirma, sin matiz, que "R2 **elimina el coste de egreso por completo**" frente a B2. La quinta captura muestra que la página vende R2 con esa misma frase ("R2 doesn't charge for egress", "Object storage without egress fees") en cuatro lugares simultáneos **y** publica en la misma tabla un cargo de $0.01/GB por Data Retrieval en la capa Infrequent Access. Ambas no pueden ser completamente correctas: o "egreso cero" se refiere exclusivamente a las transferencias de salida de la API de R2 (y entonces el titular es correcto pero incompleto), o incluye la lectura de objetos almacenados (y entonces hay una línea de coste por GB que el titular oculta). Marcado para juicio humano, no auto-resuelto. La repetición en la quinta captura **confirma que la ambigüedad es estable en el origen**, no un artefacto de un render.
