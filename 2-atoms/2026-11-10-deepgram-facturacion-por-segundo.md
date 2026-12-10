---
id: 2026-11-10-deepgram-facturacion-por-segundo.md
type: atom
certainty: solid
sources: [sources/2026-11-10-deepgram-pricing.md]
links: ["[[2026-11-10-deepgram-stt-models-precio-minuto]]", "[[2026-11-10-deepgram-voice-agent-minuto]]"]
---

## Claim

Deepgram factura por segundo de audio procesado sin redondeo a bloques: un archivo de 14 segundos se factura exactamente como 14 segundos, sin duración mínima y sin redondeo al siguiente bloque. El audio multicanal se factura por la duración total procesada en todos los canales (un archivo stereo de 10 minutos contiene 20 minutos de audio entre dos canales y factura como 20 minutos).

## Why It Matters

La facturación por segundo sin redondeo es una ventaja significativa frente a competidores que facturan por bloque mínimo (ej. 1 minuto o 30 segundos). Para flujos de trabajo con audios cortos y intermitentes, esto puede reducir los costos en un 30-70% comparado con modelos de facturación por bloque. El cálculo multicanal (duración total en todos los canales) significa que el audio estéreo o cuatralo siempre cuesta el doble, lo que es transparente pero debe considerarse en el presupuesto. Esta política de precisión a nivel de segundo beneficia especialmente a aplicaciones de voz agente donde las sesiones pueden tener períodos de silencio o actividad variable dentro de una misma conexión WebSocket.

---