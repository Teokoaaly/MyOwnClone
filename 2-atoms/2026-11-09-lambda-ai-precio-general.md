---
id: 2026-11-09-lambda-ai-precio-general
type: atom
certainty: solid
sources: [sources/2026-11-09-www-lambda-ai-pricing.md]
links: []
---

## Claim

La página de precios de Lambda AI (`lambda.ai/pricing`) ofrece tres productos principales: instancias on‑demand de GPU, clústeres de 1 clic y clústeres super. Los precios son claros y directos, con la opción de contactar al equipo para capacidad reservada a los precios más bajos. **Los nuevos precios entran en vigor el 16 de noviembre de 2026 a las 00:00 UTC**; hasta entonces los usuarios pueden ver precios actuales en su cuenta de Lambda Cloud. Todos los precios incluyen IVA/VAT/GST aplicable opcional.

## Why It Matters

La página estructura sus precios en dos categorías principales —`1‑Click Clusters` para producción con cientos de GPUs y `Instances` para despliegues autoservicio en minutos— y muestra tablas de precios por tipo de GPU (B200, H100, A100, A6000, V100, GH200, A10). El modelo de precios por hora por GPU permite comparar directamente entre productos y configuraciones, pero el cambio de precios el 16‑11‑2026 introduce una ventana de validez que los usuarios deben tener en cuenta al planificar cargas de trabajo presupuestadas. La disponibilidad de precios “custom” para compromisos de 1 año+ en clústeres significa que los casos de uso empresariales grandes requieren contacto directo, lo que segmenta el mercado entre auto‑servicio pequeño y capacidad corporativa grande.

## [FRICTION]

El cambio de precio el 16‑11‑2026 crea una ambigüedad de tiempo: los usuarios que hayan negociado precios antes de esa fecha pueden encontrarse con tarifas diferentes si renovan después. No está especificado si los precios mostrados son antes o después de impuestos (el pie de página dice “plus applicable sales tax/VAT/GST” pero no aclara si los precios por hora mostrados los incluyen o excluyen). No está claro si los planes “1 year+” para clústeres tienen precios fijos publicados o si “Talk to our team” siempre significa precios custom, lo que genera incertidumbre para presupuestar compromiso a largo plazo.

## Nota de verificación

Se leyó el archivo completo `sources/2026-11-09-www-lambda-ai-pricing.md` (95 líneas). La captura incluye una sección de introducción, una sección de clústeres de 1 clic con tablas para B200 y H100, y una sección de instancias con múltiples configuraciones de GPU. Se confirmaron 3 rangos de precio por hora para cada GPU en clústeres y 5 rangos de configuración (8‑x, 1‑x, 0.5‑x, 0.25‑x, y fracciones SXM/PCIe) en instancias. El aviso de cambio de fecha y el aviso de impuestos aparecen al final de la tabla de instancias.