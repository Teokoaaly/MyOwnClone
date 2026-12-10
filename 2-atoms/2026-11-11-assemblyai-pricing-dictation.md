---
id: 2026-11-11-assemblyai-pricing-dictation
type: atom
certainty: solid
sources: [sources/2026-11-11-assemblyai-pricing.md]
links: ["[[2026-11-11-assemblyai-pricing-sync-api]]", "[[2026-11-11-assemblyai-pricing-tts-15-por-million-caracteres]]"]
---

## Claim

Dictation API is priced at $0.62/hr as an all-inclusive rate covering the full model (Universal-3.5 Pro across 32 languages, clips up to 120 seconds), delivering finished text alongside verbatim transcript with no secondary rate for modeling or token math – one line on the bill covers the entire request.

## Why It Matters

At $0.62/hr, the Dictation API's all-inclusive pricing simplifies billing for short utterance input (up to 120 seconds) – developers pay one rate for speech-to-text + language understanding + output formatting, eliminating token-level accounting and making it straightforward to cost per-user-interaction scenarios like voice commands or short form dictation without surprise charges from model add-ons or token usage.

## [FRICTION]

> [[2026-11-10-assemblyai-pricing-dictation]] (written yesterday) documents the $0.62/hr all-inclusive rate, but the 11-11 capture reaffirms the model scope (Universal-3.5 Pro across 32 languages, 120-second clips) without noting changes – the friction risk is low for this atom since the pricing structure is stable, yet the all-inclusive claim warrants verification against actual token-based billing if users exceed the 120-second clip limit or require language coverage beyond the 32 supported, as the "one rate covers the whole request" promise may not extend to extended sessions or rare language variants.