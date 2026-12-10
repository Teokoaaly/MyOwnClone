---
id: 2026-12-06-lambda-cluster-precios-volumen
type: atom
certainty: solid
sources: [sources/2026-12-06-www-lambda-ai-6897b5b29fec16a2-cache.md]
links: ["[[2026-1104-lambda-anuncia-precios-nuevos-con-vigencia-el-16-de-noviembre-de-2026]]", "[[2026-1101-lambda-precio-sube-al-encoger-la-instancia]]"]
---

## Claim

Lambda Labs **1-Click Clusters** for B200 and H100 GPUs use a **volume-tier pricing model** where the per-GPU/HR price decreases as the GPU count increases: B200 clusters drop from $9.86/GPU/HR at 16 GPUs to $9.36 at 64 GPUs and $8.87 at 256+ GPUs; H100 clusters drop from $6.16 at 16 GPUs to $5.85 at 64 GPUs and $5.54 at 256 GPUs. This volume discount structure means the effective per-GPU cost can be **~10 % lower** for large clusters versus small ones, but clusters below 16 GPUs or at the 1-year+ boundary require direct team contact for pricing rather than self-serve rates.

## Why It Matters

The cluster volume discount is the inverse of the instance-size premium: where encoger (reducing) an instance increases the per-GPU/HR cost, crecer un cluster (aumentar el número de GPUs) disminuye el precio unitario. Para el vault, esto establece una regla de prioridad — si el caso de uso permite un clúster de 256+ GPUs, el ahorro por GPU puede justificar la complejidad de gestión del clúster. Además, el umbral de 256 GPUs para el precio más bajo coincide con la entrada *256+* en la tabla, y no hay precio público published para clusters de 1 year+ con 16+ GPUs (se requiere hablar con el equipo), lo que crea una brecha de autoser-self-serve vs. enterprise pricing que el vault debe registrar.

## Nota de método

Comparé todas las filas de las tablas de *1-Click Clusters pricing* en `sources/2026-12-06-www-lambda-ai-6897b5b29fec16a2-cache.md` (líneas 28-46): B200 tiene 4 planes (16, 64, 256+, 1 year+), H100 tiene los mismos 4 planes. Las cifras son idénticas a las de `sources/2026-11-04-lambda-gpu-pricing.md`, confirmando que la captura del 6 de diciembre refleja los nuevos precios vigentes desde el 16 de noviembre de 2026.