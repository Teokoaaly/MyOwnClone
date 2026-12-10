---
id: 2026-1107-deepgram-voice-agent
type: atom
certainty: solid
sources: [sources/2026-11-07-deepgram-pricing.md]
links: ["[[2026-1107-deepgram-tts-pricing]]", "[[2026-1107-deepgram-stt-rates]]", "[[2026-1107-deepgram-audio-intelligence]]"]
---

## Claim
Deepgram Voice Agent pricing is a single rate per minute per hour that covers speech-to-text, a managed language model, and text-to-speech. Users can bring their own LLM or TTS provider for a lower per-minute rate. The Standard tier is $0.075/min (Pay as you go) / $0.068/min (Growth), with BYO TTS reducing to $0.065/min / $0.051/min. Advanced tier is $0.163/min / $0.146/min.

## Why It Matters
Voice Agent consolidates three components (STT, LLM, TTS) into one unified rate, simplifying cost modeling for conversational AI applications. The BYO options can reduce costs by 13-30% depending on the component replaced. The Advanced tier includes more capabilities but at more than double the Standard rate, making it suitable for high-complexity use cases.

## [FRICTION]
> [[2026-1101-assemblyai-tarifas-por-hora-no-por-minuto]] (escrita hace ~4 semanas) afirma que AssemblyAI no publica precios por minuto sino por hora, mientras que Deepgram publica una tasa única por minuto de tiempo de conexión WebSocket que cubre STT + LLM + TTS. Los modelos de facturación por minuto vs por hora no pueden ser directamente comparables como "uno es correcto y el otro incorrecto" sino que representan diferentes unidades de medida para diferentes productos de voz — Deepgram cobra por minuto de conexión WebSocket activa mientras que AssemblyAI cobra por hora de audio transcrito. Ambas pueden ser ciertas para sus respectivos servicios. Marcado para juicio humano, no auto-resuelto.