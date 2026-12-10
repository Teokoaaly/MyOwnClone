---
id: 2026-1105-lambda-el-gh200-sube-a-2-59-y-se-aleja-del-h100-pcie
type: atom
certainty: solid
sources: [sources/2026-11-05-lambda-ai-pricing.md]
links: ["[[2026-1031-lambda-h200-en-el-titulo-sin-fila-de-precio]]", "[[2026-1101-lambda-instancias-1x-precios-de-gpu-de-consumo]]", "[[2026-1105-lambda-los-precios-de-instances-suben-entre-13-y-15-por-ciento-no-un-dolar-uniforme]]"]
---

## Claim
En la pestaña 1x de Instances, el **NVIDIA GH200 (96 GB, 64 vCPU, 432 GiB, 4 TiB SSD) pasa de $2,29 a $2,59** por GPU/hora, mientras que los H100 suben a $4,89 (SXM) y $3,79 (PCIe). El GH200 sigue por debajo de ambos H100, pero la distancia frente al H100 PCIe **crece**: de $1,00 ($3,29 − $2,29) a **$1,20** ($3,79 − $2,59). En el tramo barato de la misma tabla no cambia ninguna cifra: Quadro RTX 6000 $0,69, A6000 $1,09, A10 $1,29, A100 SXM $1,99 y A100 PCIe $1,99.

## Why It Matters
El GH200 es, en esta tabla, **la pieza más cercana a un H200 publicable**: el único producto de la familia Grace Hopper del catálogo y el que el vault usa como aproximación al H200 que la página anuncia en el título pero no publica ([[2026-1031-lambda-h200-en-el-titulo-sin-fila-de-precio]]). Su precio es además **el indicador de cuánto cuesta el salto de la banda de consumo a la banda de datacenter**: con el 11-04 el salto GH200→H100 SXM era de $2,29 a $4,29 y ahora es de $2,59 a $4,89, de modo que la distancia en dólares entre "casi un H200" y "un H100" **se ensancha** aunque el orden del catálogo no cambie. La consecuencia operativa para el thread de plataforma ([[2026-1101-lambda-instancias-1x-precios-de-gpu-de-consumo]]): el GH200 sigue siendo el punto de entrada razonable a un modelo grande, y **ninguna de las alternativas baratas (A10, A6000, Quadro) se ha abaratado para compensar** — el abaratamiento no existe en el catálogo, solo el alza selectiva.

## [FRICTION]
> [[2026-1031-lambda-h200-en-el-titulo-sin-fila-de-precio]] (escrita hace ~1 semana) fija el GH200 en "**$2,29/GPU/hora en instancias 1x**" como la cifra de referencia del hardware más cercano al H200 anunciado.
> Esta captura actualiza esa cifra a **$2,59** (+13,1 %): el átomo viejo sigue siendo cierto como descripción de su captura, pero la cifra que el vault cite sin fecha a partir de ahora sería errónea. La fricción es de **vigencia**, no de interpretación: el H200 sigue sin fila de precio propia.
> Marcado para juicio humano, no auto-resuelto.

## Nota de método
Fila verbatim del 2026-11-05: `| NVIDIA GH200 | 96 GB | 64 | 432 GiB | 4 TiB SSD | $2.59 |`, comparada con `| NVIDIA GH200 | 96 GB | 64 | 432 GiB | 4 TiB SSD | $2.29 |` del 2026-11-04. Diferencias en dólares calculadas sobre esas cifras.
