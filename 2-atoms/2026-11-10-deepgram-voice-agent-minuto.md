---
id: 2026-11-10-deepgram-voice-agent-minuto
type: atom
certainty: solid
sources: [sources/2026-11-10-deepgram-pricing.md]
links: ["[[2026-11-10-deepgram-stt-models-precio-minuto]]", "[[2026-11-10-deepgram-tts-precio-caracteres]]"]
---

## Claim

Deepgram Voice Agent cobra una tarifa por minuto de tiempo de conexión WebSocket que cubre STT, un modelo de lenguaje gestionado y TTS. Las tarifas son: Standard $0.075/min (Pay as you go) / $0.068/min (Growth), Standard con BYO TTS $0.065/min / $0.051/min, Custom con BYO LLM $0.065/min / $0.059/min y Custom con BYO LLM y TTS $0.050/min / $0.041/min. Advanced cuesta $0.163/min / $0.146/min y Advanced con BYO TTS $0.122/min / $0.110/min. La concurrencia está limitada por proyecto y difiere por plan: Growth permite hasta 60 conexiones concurrentes en Norteamérica y hasta 45 en Europa, Australia e India.

## Why It Matters

La estructura de Voice Agent permite traer tu propio LLM o TTS para reducir el costo por minuto en un 13-20% aproximadamente. La tarifa Standard con BYO TTS a $0.065/min representa un ahorro del 13% frente a la tarifa completa $0.075/min, mientras que Custom con BYO LLM y TTS al $0.050/min representa un ahorro del 33%. El límite de concurrencia de 60 conexiones en Growth para Norteamérica sugiere que el plan está diseñado para aplicaciones de voz agente de tamaño mediano, mientras que Enterprise puede establecer límites a tu tráfico máximo. El cálculo sobre el tiempo de conexión WebSocket (no solo el audio procesado) significa que las sesiones largas y idle también generan costo, lo que hace importante optimizar el ciclo vida de la conexión.

---