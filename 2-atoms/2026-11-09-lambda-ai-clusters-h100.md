---
id: 2026-11-09-lambda-ai-clusters-h100
type: atom
certainty: solid
sources: [sources/2026-11-09-www-lambda-ai-pricing.md]
links: []
---

## Claim

Los clústeres de 1‑Click de Lambda con NVIDIA HGX H100 también tienen tres tarifas por hora por GPU según la duración y el número de GPUs: **$6.16/GPU/hr** para compromisos de 2 semanas a 1 año con 16 GPUs, **$5.85/GPU/hr** para el mismo rango de duración con 64 GPUs, y **$5.54/GPU/hr** para 256 GPUs con el mismo rango de duración. Para compromisos de 1 año o más con 16+ GPUs, los precios son “Custom” y requieren contactar al equipo de ventas.

## Why It Matters

Al igual que la estructura B200, los clústeres H100 aplican un descuento por volumen: aumentar el número de GPUs de 16 a 64 a 256 reduce el precio por GPU/hora de $6.16 a $5.85 a $5.54. La escala de descuentos es ligeramente más pronunciada que en B200 (≈5 % de 16 a 64 GPUs, y ≈5 % de 64 a 256 GPUs). De nuevo, los compromisos de 1 año+ con 16+ GPUs requieren contacto con ventas, lo que refuerza la separación entre auto‑servicio y acuerdos corporativos.

## [FRICTION]

La diferencia de precio entre B200 y H100 en el mismo tramo de 16 GPUs es de $3.70/GPU/hr (B200 $9.86 vs H100 $6.16), aproximadamente un 37 % más barato H100. No está explicado si el descuento por volumen se aplica acumulativamente o si cada tramo tiene su propia base de precio. Al igual que con B200, la ambigüedad sobre los términos “1 year+” y qué exactamente “Custom” incluye (SLA, soporte, red, etc.) deja a los usuarios con incertidumbre para planificar compromisos a largo plazo.

## Nota de verificación

Se confirmaron tres filas de tabla para H100 en la sección de 1‑Click Clusters: duraciones “2 weeks – 1 year” con conteos de GPU 16, 64 y 256 a precios $6.16, $5.85 y $5.54 respectivamente. La cuarta fila “1 year+ | 16+ | — | Talk to our team” fue verificada como existente. Todos los valores se transcriben literalmente de la tabla HTML.