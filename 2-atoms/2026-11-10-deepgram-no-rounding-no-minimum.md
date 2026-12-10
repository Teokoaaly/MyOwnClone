---
id: 2026-11-10-deepgram-no-rounding-no-minimum.md
type: atom
certainty: solid
sources: [sources/2026-11-10-deepgram-pricing.md]
links: ["[[2026-11-10-deepgram-facturacion-por-segundo]]", "[[2026-11-10-deepgram-stt-models-precio-minuto]]"]
---

## Claim

Deepgram no cobra por silencio ni redondea el audio: un archivo de 14 segundos se factura exactamente como 14 segundos, sin duración mínima y sin redondeo al siguiente bloque. La facturación comienza desde el inicio de la conexión WebSocket o la solicitud de transcripción.

## Why It Matters

Esta política de facturación "lo que ves es lo que cobras" beneficia casos de uso con audio muy variable en duración, como voice agents con interrupciones, sesiones de dictado cortas o flujos de trabajo con muchos archivos de audio cortos. Comparado con competidores que facturan un mínimo de 1 minuto o redondean al siguiente bloque de 30 segundos o 1 minuto, Deepgram puede ofrecer ahorros significativos en estos escenarios. Para un caso de uso de 10,000 archivos de audio promedio de 20 segundos cada uno, la facturación por segundo en lugar de por bloque mínimo podría reducir los costos en un 30-50%, dependiendo de las tarifas del competidor.

---