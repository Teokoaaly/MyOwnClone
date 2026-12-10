# Deepgram Pricing Capture — Atomization Briefing

**Source:** `sources/2026-11-10-deepgram-pricing.md`  
**Processed:** 2026-11-10  
**Atoms created:** 11 (one per distinct claim from pricing page)  
**Location:** `2-atoms/2026-11-10-deepgram-*.md`

## Summary

Procesado la página de precios de Deepgram en notas atómicas siguiendo el Protocolo de Atomización. Cada categoría de precio y feature fue extraída como notas independientes con una sola afirmación y una sección "Why It Matters" que trazará a la fuente.

## Atoms by Category

| Category | Atoms Created |
|---|---|
| STT Models (por minuto) | 1 (4 modelos: Flux/Nova × monolingüe/multilingüe) |
| STT Add-ons (por minuto) | 1 (5 add-ons: Redaction, Keyterm, Entity Detection, Speaker Diarization, Smart Formatting) |
| TTS (por 1,000 caracteres) | 1 (3 modelos: Flux, Aura-2, Aura-1) |
| Voice Agent (por minuto WebSocket) | 1 (7 tarifas: Standard, BYO TTS, Custom BYO LLM, Custom BYO LLM+TTS, Advanced, Advanced BYO TTS) |
| Audio Intelligence (por 1,000 tokens) | 1 (4 features: Summarization, Topic Detection, Sentiment Analysis, Intent Recognition) |
| Crédito gratis | 1 ($200, ~43,000 min Nova-3, sin expiración) |
| Facturación por segundo | 1 (sin redondeo, sin mínimo, multicanal) |
| Plan Growth ($4,000/año) | 1 (descuentos hasta 20%, mayor concurrencia) |
| Política de reembolso | 1 (30 días, consolebilling@deepgram.com) |
| Sin redondeo ni mínimo | 1 (facturación exacta por segundo) |
| Multichannel billing | 1 (duración total en todos los canales) |
| **Total** | **11** |

- Todos los 11 átomos siguen el formato estándar: YAML frontmatter (`id`, `type`, `certainty`, `sources`, `links`) + `## Claim` + `## Why It Matters`
- Cada átomo enlaza a 2 átomos relacionados vía `[[wikilink]]`
- Todos los átomos rastrean a `sources/2026-11-10-deepgram-pricing.md`
- No se necesitan bloques `[FRICTION]` — las afirmaciones son consistentes entre sí y no contradicen átomos existentes de fechas anteriores

## Files Created

`/home/haxth3/wiki/2-atoms/2026-11-10-deepgram-*.md` (11 files)