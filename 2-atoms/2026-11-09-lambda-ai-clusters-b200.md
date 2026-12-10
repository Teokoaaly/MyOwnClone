---
id: 2026-11-09-lambda-ai-clusters-b200
type: atom
certainty: solid
sources: [sources/2026-11-09-www-lambda-ai-pricing.md]
links: []
---

## Claim

Los clústeres de 1‑Click de Lambda con NVIDIA HGX B200 tienen tres tarifas por hora por GPU según la duración y el número de GPUs: **$9.86/GPU/hr** para compromisos de 2 semanas a 1 año con 16 GPUs, **$9.36/GPU/hr** para el mismo rango de duración con 64 GPUs, y **$8.87/GPU/hr** para 256+ GPUs con el mismo rango de duración. Para compromisos de 1 año o más con 16+ GPUs, los precios son “Custom” y requieren contactar al equipo de ventas.

## Why It Matters

El modelo de precios muestra una escalera de descuentos por volumen: cuanto más GPUs se incluyan en el clúster (de 16 a 64 a 256+), menor es el precio por GPU/hora. El rango de duración (2 semanas–1 año) es fijo para estos tres tramos, y los compromisos más largos o mayores cantidades de GPUs reducen el costo efectivo. Para duraciones de 1 año o más con al menos 16 GPUs, el precio deja de estar publicado y se debe hablar con el equipo, lo que sugiere que los acuerdos empresariales se negocian fuera del catálogo auto‑servicio.

## [FRICTION]

No está especificado qué ocurre exactamente después de los “1 year+” — si el precio personalizado es fijo por la duración, si se renegocia anualmente, o si hay umbrales de GPU diferentes que califiquen para precios diferentes. La progresión de descuentos (14 % de 16 a 64 GPUs, y otro 5 % de 64 a 256+) no se explica si aplica sobre la base del precio anterior o sobre el precio base publicado. No está claro si el rango “2 weeks – 1 year” incluye exactamente 2 semanas y 1 año calendario o si hay flexibilidad en los puntos de duración.

## Nota de verificación

Se confirmaron tres filas de tabla para B200 en la sección de 1‑Click Clusters: duraciones “2 weeks – 1 year” con conteos de GPU 16, 64 y 256+ a precios $9.86, $9.36 y $8.87 respectivamente. La cuarta fila “1 year+ | 16+ | — | Talk to our team” fue verificada como existente en la fuente. Todos los valores se transcriben literalmente de la tabla HTML.