id: 2026-1109-deepgram-tts-y-voice-agent
type: atom
certainty: solid
sources: [sources/2026-11-09-deepgram-com-pricing.md]
links: ["[[2026-1109-deepgram-precios-por-modelo]]", "[[2026-1101-deepgram-enterprise-selfhost-nvidia-y-endpoint-eu]]"]
--

## Claim

Deepgram TTS is billed per 1,000 characters of input text with three model tiers: Flux TTS at $0.0450/1k characters across all plans, Aura-2 at $0.030/1k characters (Pay as you go) / $0.027/1k characters (Growth), and Aura-1 at $0.0150/1k characters (Pay as you go) / $0.0135/1k characters (Growth). Voice Agent pricing covers the full pipeline (STT + managed LLM + TTS) at $0.075/min (Pay as you go) / $0.068/min (Growth), with BYO TTS/LLM reducing the rate to $0.065/min and $0.051/min respectively. Voice Agent is also calculated on WebSocket connection time, with concurrency limits of up to 60 (North America, Growth) and up to 45 (Europe, Australia, India).

## Why It Matters

The TTS pricing tiering by model gives users a trade-off between cost and personality/quality, with Aura-1 being the most economical for simple read-aloud use cases and Aura-2 offering more natural voices at a moderate premium. The Voice Agent bundle unifies STT, LLM, and TTS under a single per-minute rate, which simplifies cost estimation for voice applications but locks users into Deepgram's managed pipeline unless they bring their own components, in which case the savings are modest (~13-14% with BYO TTS). The concurrency limits are a practical constraint for scaling voice agents, especially in regions outside North America where the limit drops to 45 connections.

## [FRICTION]

> [[2026-1103-deepgram-tts-por-mil-caracteres-aura-flux]] (escrita hace 3 semanas) detalla los rates de TTS por modelo y plan, pero la captura del 11-03 y la del 11-09 coinciden byte a byte en los valores mostrados, lo que sugiere estabilidad en la matriz de precios. Sin embargo, la fricción persiste sobre si el anuncio de Flux TTS (\$1 en créditos por cada \$1 gastado, hasta \$500 hasta el 31/12/2026) se aplica automáticamente o requiere una activación de Console, y si el crédito gratuito caduca exactamente al cierre de ese día o se extiende el último día de diciembre.

> El anuncio de Flux TTS dice \"$1 in credits for every $1 spent, up to $500, through Dec. 31, 2026\", pero no aclara si el crédito se concede al momento del primer depósito o se acumula gradualmente con el consumo. Esto afecta el cálculo del costo efectivo durante los primeros meses de uso y queda sin resolver sin una segunda observación que confirme el mecanismo de otorgamiento.

Ambas no pueden ser completamente correctas: o el crédito se otorga al instante y está disponible inmediatamente, o se acumula progresivamente y no está fully disponible hasta después de cierto consumo. Marcado para juicio humano, no auto-resuelto.