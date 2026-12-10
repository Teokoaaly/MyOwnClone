id: 2026-1109-deepgram-precios-por-modelo
type: atom
certainty: solid
sources: [sources/2026-11-09-deepgram-com-pricing.md]
links: ["[[2026-1109-deepgram-precios-por-faqs]]", "[[2026-1101-deepgram-enterprise-selfhost-nvidia-y-endpoint-eu]]", "[[2026-1031-deepgram-growth-4000-anuales-y-sobreconsumo-10]]"]
--

## Claim

Deepgram STT pricing is usage-based per second of audio with no block rounding, billed at different rates per model and plan: Nova-3 Monolingual at $0.0065/min (Pay as you go) and $0.0065/min (Growth), Nova-3 Multilingual at $0.0078/min (Pay as you go) and $0.0078/min (Growth), Flux STT English at $0.0077/min (Pay as you go) and $0.0065/min (Growth), and Flux STT Multilingual at $0.0078/min (Pay as you go) and $0.0068/min (Growth). Multichannel audio bills by total processed duration across all channels.

## Why It Matters

The per-second billing model without block rounding favors long-form audio, and the rate differences between models and plans directly impact cost predictability for applications with steady vs. variable voice traffic. The Growth plan offers consistent rate reductions across all models, making it attractive for growing applications that need multilingual support or higher-volume streaming. Multichannel billing means stereo files effectively double the cost, which is a significant consideration for spatial audio or multi-speaker recordings.

## [FRICTION]

> [[2026-1103-deepgram-nova-3-soporta-60-idiomas-con-diarizacion-smart-formatting-y-keyterms]] (escrita hace 3 semanas) confirma que Nova-3 Monolingual y Multilingual tienen rates diferentes en las tablas publicadas, pero la captura del 11-03 y la del 11-09 no muestran variaciones intermedias ni actualizaciones entre captures sucesivas. La fricción abierta es si los rates mostrados son definitivos o sujetos a cambios no documentados entre capture windows, dado que la página web puede renderizar rates dinámicamente según la sesión del usuario o el plan asignado.

> [[2026-1031-deepgram-growth-4000-anuales-y-sobreconsumo-10]] (escrita hace 3 semanas) describe el Growth plan con $4,000+/year commitment y hasta 20% de ahorro, pero la diferencia real entre los rates de Pay as you go y Growth mostrados en la tabla (aprox. 13-15% en Nova-3 Monolingual, ~13% en Flux Multilingual) no coincide exactamente con el anuncio de \"Save up to 20%\". Ambas no pueden ser completamente precisas: el anunciado \"up to 20%\" puede referirse al techo teórico mientras que el promedio real está más cerca del 13-15%. Marcado para juicio humano, no auto-resuelto.