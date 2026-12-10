---
id: 2026-11-10-deepgram-multichannel-billing.md
type: atom
certainty: solid
sources: [sources/2026-11-10-deepgram-pricing.md]
links: ["[[2026-11-10-deepgram-facturacion-por-segundo]]", "[[2026-11-10-deepgram-stt-models-precio-minuto]]"]
---

## Claim

Deepgram factura el audio multicanal por la duración total procesada en todos los canales: un archivo de 10 minutos en estéreo contiene 20 minutos de audio entre dos canales y se factura como 20 minutos. No hay cargo adicional por canal, sino que se suma la duración total.

## Why It Matters

Para aplicaciones que usan audio estéreo o multicanal (entrevistas, llamadas conferencia, voces de múltiples personas), el costo se duplica respecto al audio mono. Un usuario que espera pagar 10 minutos de grabación con audio estéreo terminará pagando 20 minutos. Este modelo de facturación es transparente una vez conocido, pero requiere consideración presupuestal al diseñar flujos de trabajo con audio multicanal. Para comparar: un archivo de 1 hora en estéreo costaría lo mismo que 1 hora en mono si Deepgram cobrara por bloque mínimo, pero bajo su modelo de facturación por segundo, el costo es el doble. Los equipos deben diseñar sus pipelines teniendo en cuenta que el audio estéreo "cuesta el doble" independientemente de la modelo de facturación por segundo o por bloque.

---