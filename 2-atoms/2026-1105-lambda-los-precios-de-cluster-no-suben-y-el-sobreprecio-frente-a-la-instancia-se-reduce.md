---
id: 2026-1105-lambda-los-precios-de-cluster-no-suben-y-el-sobreprecio-frente-a-la-instancia-se-reduce
type: atom
certainty: solid
sources: [sources/2026-11-05-lambda-ai-pricing.md]
links: ["[[2026-1101-lambda-cluster-mas-caro-que-la-instancia-del-mismo-gpu]]", "[[2026-1104-lambda-la-nota-de-precios-nuevos-no-aparece-en-las-tablas-de-clusters]]", "[[2026-1105-lambda-los-precios-de-instances-suben-entre-13-y-15-por-ciento-no-un-dolar-uniforme]]"]
---

## Claim
En la captura del 2026-11-05 **las dos tablas de 1-Click Clusters mantienen sus cifras por sexta vez consecutiva** —NVIDIA HGX B200 a **$9,86** (16 GPUs), **$9,36** (64) y **$8,87** (256+), y NVIDIA H100 a **$6,16** (16), **$5,85** (64) y **$5,54** (256), con el tramo "1 year+" sin cifra publicada—, mientras que las tablas de Instances sí suben. La consecuencia aritmética es que **el sobreprecio del cluster sobre la instancia se estrecha**: frente al B200 8x de $7,69, el cluster de 16 pasa de **+47,4 % a +28,2 %**; frente al H100 8x de $4,59, el cluster de 16 pasa de **+54,4 % a +34,2 %**. El pie de las tablas de cluster **sigue siendo el corto** (*"\\* plus applicable sales tax/VAT/GST"*), sin fecha de vigencia ni mención a la cuenta, igual que en el 11-04.

## Why It Matters
La asimetría del 2026-11-16 queda delimitada: **solo se recoloca el precio de Instances; el de cluster no se anuncia ni se mueve**, lo que confirma la lectura del átomo del 11-04 ([[2026-1104-lambda-la-nota-de-precios-nuevos-no-aparece-en-las-tablas-de-clusters]]) ahora con la confirmación del lado del precio. Y al moverse solo una mitad del catálogo, **el formato cluster se vuelve relativamente más competitivo** de un día para otro, sin que ninguna cifra de cluster haya cambiado: el "cluster = premium caro" que el vault tenía cuantificado en +47 %/+54 % se queda en +28 %/+34 %. Para el thread de escala de hosting ([[2026-1031-lambda-b200-cluster-precio-por-gpu-hr-segun-tamano]]) esto significa que **toda comparación de coste entre "una instancia" y "un cluster" que use cifras anteriores al 11-05 está desactualizada en el lado de la instancia**.

## [FRICTION]
> [[2026-1101-lambda-cluster-mas-caro-que-la-instancia-del-mismo-gpu]] (escrita hace ~4 semanas) afirma que el sobreprecio del cluster frente a la instancia es de "aproximadamente **+47 % en B200 y +54 % en H100**", y lo cierra como conclusión accionable ("el punto de entrada barato es una instancia self-serve").
> La captura del 2026-11-05 presiona esa magnitud: los importes del cluster ($9,86 y $6,16) siguen intactos, pero la instancia que contra ellos se compara ha subido, de modo que el sobreprecio medido es ahora **+28,2 % y +34,2 %**. La conclusión cualitativa (el cluster es más caro que la instancia) se sostiene; las cifras concretas del átomo viejo **no**.
> Ambas no pueden ser completamente correctas. Marcado para juicio humano, no auto-resuelto.

## Nota de método
Precios de cluster verbatim en `sources/2026-11-05-lambda-ai-pricing.md` y comparados con `sources/2026-11-04-lambda-gpu-pricing.md` (idénticos, sin ninguna línea de cluster en el `diff`). Los porcentajes son aritmética sobre esas cifras y sobre el B200 8x ($7,69) y el H100 8x ($4,59) de la misma captura.
