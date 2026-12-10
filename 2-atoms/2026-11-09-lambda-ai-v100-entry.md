---
id: 2026-11-09-lambda-ai-v100-entry
type: atom
certainty: solid
sources: [sources/2026-11-09-www-lambda-ai-pricing.md]
links: []
---

## Claim

Las instancias de GPU V100 de Lambda AI cuestan **$0.79/GPU/hr** en la configuración 8‑x (8 instancias), con 16 GB de VRAM, 88 vCPUs, 448 GiB de RAM y 5.8 TiB de SSD. Es la opción de entrada más económica de la tabla de instancias.

## Why It Matters

A $0.79/GPU/hr, la V100 es aproximadamente el 87 % más barata que una B200 8‑x ($6.69) y un 84 % más barata que una H100 8‑x ($3.99). Es la opción adecuada para cargas de trabajo que no requieren las últimas generaciones de GPU pero aún así necesitan capacidades de cálculo paralelo, como desarrollo, pruebas o cargas de trabajo de inferencia ligeras. El costo mensual aproximado para una instancia 8‑x V100 (730 hrs/mes) sería de ~$456, lo que la hace accesible para proyectos con presupuestos limitados.

## [FRICTION]

El precio de la V100 ($0.79) es significativamente más bajo que las generaciones actuales (H100 a $3.99, A100 a $2.79), pero la VRAM de 16 GB puede ser un cuello de botella para modelos de lenguaje o pipelines de datos modernos que típicamente requieren 40 GB–80 GB. No está especificado si el precio de $0.79 incluye el mismo nivel de SLA, red o soporte que las GPU más caras, o si es un precio “best‑effort” sin garantías de servicio. El aviso de cambio de precio el 16‑11‑2026 también se aplica a esta configuración, aunque la fracción de cambio de precio pueda ser pequeña en términos absolutos.

## Nota de verificación

El precio $0.79/GPU/hr para V100 en configuración 8‑x fue extraído de la quinta sub‑tabla de la sección de instancias (fila 61 de la fuente). Los metadatos de VRAM (16 GB), vCPUs (88), RAM (448 GiB) y almacenamiento (5.8 TiB SSD) coinciden exactamente con la fuente. El aviso de cambio de precio al final de la tabla también se verificó en esta fila.