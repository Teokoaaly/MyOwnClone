---
id: 2026-12-11-assemblyai-stt-sync
type: atom
certainty: solid
sources: [sources/2026-12-11-assemblyai-pricing.md]
links: ["[[2026-12-11-assemblyai-stt-3-7]]", "[[2026-12-11-assemblyai-stt-realtime]]"]
---

## Claim
Sync Speech-to-Text API delivers finished transcripts in a single API call at $0.30/hr, with per-word timing and confidence across 32 languages. Process up to 20 minutes per request with results in ~134 ms (p50).

## Why It Matters
The Sync API at $0.30/hr matches the Realtime base rate but offers different value: single-call delivery, no WebSocket management, and per-word timing/confidence. Ideal for batch processing short clips under 20 minutes without the operational overhead of a persistent connection.

## [FRICTION]
> [[2026-12-11-assemblyai-stt-realtime]] (escrita hace minutos) cobra $0.30/hr para el modelo base pero requiere WebSocket y conexión persistente. El Sync API ofrece entrega en llamada única sin mantenimiento de conexión, pero ambas cobran la misma tarifa horaria. Ambas no pueden ser completamente correctas sobre el valor diferencial. Marcado para juicio humano, no auto-resuelto.