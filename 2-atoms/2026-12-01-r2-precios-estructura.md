---
id: 2026-12-01-r2-precios-estructura
type: atom
certainty: solid
sources: [sources/2026-12-01-cloudflare-r2-pricing.md]
links: ["[[2026-1104-r2-tabla-de-precios-sin-cambios-en-cuarta-captura-del-slug]]", "[[2026-1031-backblaze-b2-storage-pricing]]"]
---

## Claim
R2 tiene una estructura de precios de dos clases de almacenamiento (Standard y Infrequent Access) con diferentes niveles de acceso y costos: Standard Storage a $0.015/GB-month después de 10 GB free, y Infrequent Access a $0.01/GB-month con costos por operación Class A/B que varían según frecuencia de acceso.

## Why It Matters
La distinción entre clases de acceso permite optimizar costos según el patrón de uso: datos calientes usan Standard, datos Cold use Infrequent Access, y ambos tienen operaciones Class A (escritura/listado) y Class B (lectura) con tramos gratuitos y precios diferenciados después de los límites gratis.
