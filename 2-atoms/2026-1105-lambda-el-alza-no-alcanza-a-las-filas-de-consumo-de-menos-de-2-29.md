---
id: 2026-1105-lambda-el-alza-no-alcanza-a-las-filas-de-consumo-de-menos-de-2-29
type: atom
certainty: solid
sources: [sources/2026-11-05-lambda-ai-pricing.md]
links: ["[[2026-1101-lambda-instancias-1x-precios-de-gpu-de-consumo]]", "[[2026-1101-lambda-presupuesto-4-euros-ordena-de-magnitud-gpu]]", "[[2026-1105-lambda-los-precios-de-instances-suben-entre-13-y-15-por-ciento-no-un-dolar-uniforme]]"]
---

## Claim
La subida de precios de la tabla de Instances del 2026-11-05 **solo afecta a las filas cuyo precio era de $2,29 o más**. Las filas de consumo barato **conservan exactamente su cifra anterior**: NVIDIA Tesla V100 **$0,79** (16 GB), NVIDIA Quadro RTX 6000 **$0,69** (24 GB), NVIDIA A6000 **$1,09** (48 GB), NVIDIA A10 **$1,29** (24 GB) y NVIDIA A100 40 GB / A100 PCIe **$1,99** — todas idénticas a las de la captura del 2026-11-04. En cambio suben NVIDIA HGX B200 ($6,69→$7,69), NVIDIA HGX H100 ($3,99→$4,59), NVIDIA HGX A100 80 GB ($2,79→$3,19), los B200 SXM6 ($6,79/$6,89/$6,99 → $7,79/$7,89/$7,99), los H100 SXM ($4,09/$4,19/$4,29 → $4,69/$4,79/$4,89), el H100 PCIe 1x ($3,29→$3,79) y el GH200 ($2,29→$2,59). No hay ninguna fila con precio entre $1,99 y $2,29 que permita precisar el umbral.

## Why It Matters
Deja intacto el suelo del catálogo y, por tanto, **la conclusión de presupuesto del vault no se mueve**: la GPU más barata sigue siendo el Quadro RTX 6000 a $0,69/GPU-hora, así que el argumento de [[2026-1101-lambda-presupuesto-4-euros-ordena-de-magnitud-gpu]] (el cloud GPU está dos órdenes de magnitud por encima del techo de ≤ €4/mes) sigue apoyado en la misma cifra, no en una que haya dejado de ser vigente. Y corrige la lectura "Lambda ha subido los precios": lo que ha subido es **la gama de GPU de training/inferencia de gama alta**, mientras que la cola de GPU de consumo que el vault usa como referencia comparativa ([[2026-1101-lambda-instancias-1x-precios-de-gpu-de-consumo]]) mantiene su precio — lo que hace el alza máscara: **el catálogo no se encarece de forma uniforme**, y una comparación entre proveedores basada en "la GPU más barata" seguiría siendo válida mientras que una basada en H100/B200 ya no lo es con las cifras del 11-04.

## Nota de método
Comparación fila a fila de la columna PRICE/GPU/HR de las cuatro tablas de Instances entre `sources/2026-11-04-lambda-gpu-pricing.md` y `sources/2026-11-05-lambda-ai-pricing.md`. Verificado que el `diff` no toca ninguna fila de $1,99 o menos.
