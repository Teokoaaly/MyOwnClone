---
id: 2026-11-29-assemblyai-keyterms-prerecorded
type: atom
certainty: solid
sources: [sources/2026-11-29-assemblyai-pricing.md, sources/2026-12-03-assemblyai-pricing.md]
links: ["[[2026-11-29-assemblyai-stt-base]]", "[[2026-1101-assemblyai-addons-prerecordado-diarizacion-keyterms-medical]]"]
---

## Claim
Los add-ons de Keyterms Prompting del Pre-recorded Speech-to-Text de AssemblyAI se cobran **$0.05/hr adicionales al modelo base**: **$0.05/hr en AssemblyAI-STT-3.7 New** y **Included en Universal-2**. Keyterms acepta "up to 1000 words or phrases (maximum 6 words per phrase)".

## Why It Matters
El add-on de Keyterms permite incrustar hasta 1000 palabras o frases clave (máximo 6 palabras por frase) para guiar la transcripción. A $0.05/hr sobre Universal-2 ($0.15 → $0.20/hr), esto representa un **+33 % de incremento** sobre la tarifa base. Para clones que ofrecen búsqueda semántica sobre transcripciones, el costeo debe reflejar si Keyterms es un diferenciador valioso o un costo operativo adicional que el cliente puede prescindir. El patrón de cobro por hora (no por minuto) mantiene la consistencia de la arquitectura de costes: cada feature activa multiplica la tarifa base, así que el precio "de entrada" que se comunica al cliente ($0.15/hr) nunca es el precio real de un pipeline con keyterms activado.

## [FRICTION]
> [[2026-1101-assemblyai-addons-prerecordado-diarizacion-keyterms-medical]] (escrita hace ~8 semanas) afirma que "Keyterms Prompting $0.05/hr en Universal-3.5 Pro pero \"Included\" en Universal-2". La captura del 11-29 usa el nombre **AssemblyAI-STT-3.7 New** en lugar de Universal-3.5 Pro, pero la estructura de pricing se mantiene: **$0.05/hr en el modelo nuevo vs Included en Universal-2**. Si el modelo anterior (Universal-3.5 Pro) cobraba $0.05/hr y el nuevo (AssemblyAI-STT-3.7 New) también cobra $0.05/hr, entonces no hay discrepancia de precio — solo de nombre. Si el modelo antiguo incluía keyterms gratis y el nuevo cobra, entonces sí hay fricción. Dado que ambas aparecen como "$0.05/hr" en la captura actual, la fricción parece residir en el cambio de nombre de modelo, no en el precio. Marcado para juicio humano, no auto-resuelto.