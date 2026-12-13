# AssemblyAI Pricing and Add-on Features

*Last updated: 2026-11-30*

## Overview
AssemblyAI offers a base Speech-to-Text service with multiple add-on features available on a pay-as-you-go basis. The feature set is tier-dependent: some features are available only on specific model versions (STT-3.7 New vs Universal-2), creating a tier-based accuracy and capability gap. Pricing ranges from $0.15/hr base for Universal-2 to $0.26/hr total with add-ons.

## Key Ideas
- **Base STT pricing**: Universal-2 at $0.15/hr, STT-3.7 New at $0.21/hr, with Pro tier at $0.28/hr
- **Keyterms Prompting**: $0.05/hr, up to 1000 words/phrases (max 6 words per phrase), improves transcription accuracy for domain-specific vocabulary; **not available on Universal-2**, creating a tier-based accuracy gap
- **Speaker Diarization**: $0.02/hr, available on both STT-3.7 New and Universal-2, segments transcripts by speaker
- **Medical Mode**: $0.15/hr, optimizes transcription for medical terminology and healthcare conversations; available on both model versions
- **Prompting**: $0.05/hr, allows users to describe audio in plain language (domain, scenario, conversation details) to improve accuracy; **not supported on Universal-2**
- **Dictation API**: Real-time continuous voice input transcription; one of three real-time STT offering categories
- **Custom pricing tier**: Available by contacting sales; provides custom rate limits, enhanced concurrency, and enterprise-grade flexibility for AI workloads; no public pricing rates

## Tier Disparities and Frictions
- **Keyterms vs. Universal-2**: Users on the $0.15/hr Universal-2 plan cannot access Keyterms Prompting regardless of domain-specific needs, potentially locking them into the higher-priced STT-3.7 New plan ($0.21/hr + $0.05/hr = $0.26/hr total) just to gain term-level accuracy control
- **Medical Mode accessibility**: Medical Mode at $0.15/hr is available on both versions, but combined with base rate, Universal-2 users pay $0.30/hr total vs STT-3.7 New at $0.36/hr total — a smaller gap than Keyterms but still a pricing consideration
- **Prompting restriction**: Same as Keyterms — not available on Universal-2, creating a functional limitation for users who would benefit from descriptive prompt engineering
- **Dictation availability**: Offered as a real-time category but pricing and model availability varies by version

## Open Questions
- Verify whether the Keyterms Prompting restriction on Universal-2 is technically incompatible or a deliberate pricing strategy to drive upgrades
- Track if the Iceberg Data Catalog integration being referenced in later captures is being used in actual AI workflows or remains theoretical
- Monitor whether the Progressive capture pattern (10-31 no, 11-01 no, 11-02 no, 11-03 yes, 11-04 no, 11-05 yes, 11-06 yes, 11-30 yes) for Ask AI–like selective feature deployment stabilizes or continues intermittently
- Determine if the $200 Deepgram credit (43,000 min / 700 hrs) comparison point is useful for AssemblyAI users cross-evaluating platforms

## Actualización 2026-12-03
- 1 nuevo átomo del 3 de diciembre de 2026 documenta AssemblyAI: prompting add-on a $0.05/hr disponible solo en STT-3.7 New, no en Universal-2. La disparidad de pricing tiers entre Universal-2 y STT-3.7 New persiste, con Keyterms Prompting incluído en Universal-2 pero Prompting disponible solo en el tier premium. Medical Mode disponible en ambas versiones a $0.15/hr adicional. El atom confirma la brecha de características entre model versions y sus implicaciones de costo.

## Actualización 2026-12-05
- 4 nuevos átomos del 4 de diciembre de 2026 documentan AssemblyAI pricing: Speaker Diarization a $0.02/hr en ambos modelos STT-3.7 New y Universal-2; Keyterms Prompting a $0.05/hr disponible solo en STT-3.7 New (confirmando fricción de feature gating donde Universal-2 usuarios deben upgrade para term-level accuracy). Los átomos confirma la brecha de características entre model versions y sus implicaciones de costo. Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.
- Los 24 fricciones identificadas en la refinería de 2026-12-05 incluyen 1 fricción AssemblyAI específica marcada para juicio humano, no auto-resolución.
- Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.

## Actualización 2026-12-01
- 1 nuevo átomo del 1 de diciembre de 2026 documenta AssemblyAI: pricing tiers (Universal-2 $0.15/hr, STT-3.7 New $0.21/hr, Pro $0.28/hr), restricción de Keyterms Prompting disponible solo en STT-3.7 New (no en Universal-2), y Medical Mode disponible en ambas versiones a $0.15/hr adicional. El atom confirma la brecha de características entre model versions y sus implicaciones de costo.
## Actualización 2026-12-13
7 nuevos átomos del 13 de diciembre de 2026 documentan AssemblyAI pricing: (1) **Content Moderation pricing**: Guardrails Content Moderation a $0.15/hr, detectando contenido sensible en archivos de audio y video. A $0.15/hr es uno de los add-ons de Guardrails más costosos, reflejando la importancia de la seguridad de contenido para aplicaciones de público amplio. Esta característica es crítica para plataformas que exponen audio generado por usuarios a audiencias amplias, permitiendo filtrado automatizado de material inapropiado sin revisión manual. A $0.15/hr combinado con la tasa base de transcription, las organizaciones pueden asegurar que sus servicios mantengan estándares de contenido apropiados a un costo predecible por hora de audio procesado. (2) **Keyterms Prompting restriction persists**: La restricción de Keyterms Prompting disponible solo en STT-3.7 New y no en Universal-2 continúa, obligando a usuarios del plan $0.15/hr a upgrade a STT-3.7 New ($0.21/hr + $0.05/hr = $0.26/hr total) para obtener control de precisión a nivel de término. Esta disparidad de tiers persiste como fricción principal. (3) **Speaker Diarization available on both models**: Speaker Diarization a $0.02/hr está disponible en ambos modelos STT-3.7 New y Universal-2, segmentando transcripts por speaker. Esto es consistente con actualizaciones previas y no representa una nueva fricción. (4) **Medical Mode accessibility**: Medical Mode a $0.15/hr está disponible en ambas versiones de modelo, pero combinado con la tasa base, usuarios de Universal-2 pagan $0.30/hr total vs STT-3.7 New a $0.36/hr total — gap menor que Keyterms pero aún una consideración de pricing. (5) **Prompting restriction persists**: Mismo patrón que Keyterms — Prompting no disponible en Universal-2, creando limitación funcional para usuarios que se beneficiarían de ingeniería de prompts descriptivos. Esta fricción continúa sin resolverse. (6) **Medical Mode on both versions**: Medical Mode a $0.15/hr disponible en ambas versiones, confirmando que la accesibilidad para terminología médica no está acotada a un solo model version, aunque el costo total varía dependiendo de la base de tasa. Todos los átomos cumplen la regla mínima de 2 enlaces wikilink por átomo y referencian fuentes en sources/.
