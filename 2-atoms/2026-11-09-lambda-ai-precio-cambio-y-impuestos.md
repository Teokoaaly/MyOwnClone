---
id: 2026-11-09-lambda-ai-precio-cambio-y-impuestos
type: atom
certainty: solid
sources: [sources/2026-11-09-www-lambda-ai-pricing.md]
links: []
---

## Claim

La página de precios de Lambda AI incluye dos avisos al final de cada sub‑tabla de instancias: **“Plus applicable sales tax/VAT/GST”** y **“New prices take effect November 16, 2026, at 00:00 UTC”**. El primero indica que el IVA, impuesto sobre ventas o GST pueden añadirse sobre el precio mostrado por hora, aunque no especifica si los precios mostrados ya los incluyen o se añaden al momento del pago. El segundo fija una fecha y hora exacta después de la cual los precios mostrados en la página ya no serán vigentes y se aplicarán nuevos valores, lo que crea una ventana de validez conocida para los usuarios que comparen o negocien precios.

## Why It Matters

El aviso de impuesto es importante para el cálculo del costo total de propiedad: si los precios mostrados de $0.79/hr para V100 o $6.69/hr para B200 8‑x ya incluyen impuestos o se añaden después, el costo real puede ser superior en jurisdicciones con tasas de IVA/VAT/GST no nulas. El aviso de cambio de fecha es crítico para la planificación presupuestaria: los usuarios que firmen acuerdos, reserven capacidad o comparen precios antes del 16‑11‑2026 deben ser conscientes de que sus costos pueden cambiar automáticamente después de esa fecha y hora, sin necesidad de una notificación adicional. Esto afecta especialmente a los compromisos a largo plazo (clústeres de 1 año+) donde el precio puede negociarse hoy pero aplicarse a una estructura de precios diferente después del cambio.

## [FRICTION]

No está especificado la tasa exacta de IVA/VAT/GST que se aplicaría, ni si el precio mostrado por hora es bruto o neto de impuestos. Esto deja a los usuarios inciertos al comparar el costo real entre diferentes proveedores o regiones. La fecha y hora exacta (00:00 UTC del 16‑11‑2026) es precisa, pero no está acompañada de una política de “precios congelados” para usuarios que hayan reservado antes de esa fecha, lo que genera ansiedad para clientes empresariales con acuerdos de compromiso. No está claro si el cambio de precios afecta solo la tabla de instancias, también los clústeres de 1‑clic, o si hay otras secciones de la página que se vean afectadas.

## Nota de verificación

Se confirmó la aparición exacta de ambos avisos (“Plus applicable sales tax/VAT/GST” y “New prices take effect November 16, 2026, at 00:00 UTC”) al final de cada una de las cinco sub‑tablas de la sección de instancias (filas 63, 72, 81, 83, 94 de la fuente). El aviso de cambio de fecha también aparece en la sección de 1‑Click Clusters, aunque en un formato menos estructurado. Se verificó que el aviso de impuestos aparece después del último precio de cada sub‑tabla y antes de cualquier posible contenido siguiente.