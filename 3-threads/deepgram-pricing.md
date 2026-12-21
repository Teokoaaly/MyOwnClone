# Deepgram Pricing and Speech-to-Text Tiers

*Last updated: 2026-12-20*

## Overview
Deepgram offers speech-to-text transcription with multiple pricing tiers designed for different use cases, from casual evaluation to enterprise-scale production. The pricing structure distinguishes between base transcription rates, add-on features, and specialized modes, with significant cost variation across tiers and features.

## Key Ideas

- **Base tier pricing**: Per-hour rates varying by model and features, from entry-level to premium packages
- **Model variants**: Different speech-to-text models with varying accuracy, language support, and feature sets
- **Add-on features**: Keyterms prompting, domain-specific prompting, medical mode, and other specialized add-ons at additional cost
- **Real-time vs. batch**: Distinct pricing for real-time transcription versus batch processing of recorded audio
- **Free tier**: Limited free access for evaluation and light usage, with specific hour caps and feature restrictions
- **Volume discounts**: Potential cost reductions for high-volume usage, though specific thresholds vary

## Pricing Tiers

- **Entry-level tier**: Base rate for core transcription functionality with standard language support
- **Premium tier**: Enhanced model with improved accuracy, additional languages, and advanced features
- **Medical mode**: Specialized optimization for healthcare terminology at premium rate
- **Real-time tier**: Per-hour pricing for live speech-to-text transcription capabilities
- **Dictation tier**: Highest per-hour rate for specialized recorded audio transcription needs

## Tier Disparities and Frictions

- **Cost differential across models**: Significant price variation ($0.03/hr to $0.62/hr) creates decision friction for users with specific accuracy or feature requirements
- **Add-on cost accumulation**: Multiple add-ons (keyterms, medical, domain prompting) can increase base cost by 50-100% or more
- **Real-time vs. batch pricing**: Real-time transcription typically costs 2-3x more than equivalent batch processing
- **Feature gating**: Certain capabilities (medical terminology, domain-specific vocabulary) require additional add-on purchases on top of base tier

## Open Questions

- Verify whether the accuracy differences between models justify the price differential for specific use cases
- Track if add-on pricing reflects actual feature value or is primarily a tier-separation strategy
- Determine if real-time pricing reflects true cost structure or is strategically positioned higher
- Assess whether the free tier limitations (hour caps, feature restrictions) effectively guide users to appropriate paid plans

## Actualización 2026-12-20
7 nuevos átomos del 20 de diciembre de 2026 documentan Deepgram pricing y tiers de speech-to-text. **Base tier pricing**: Range from $0.03/hr for entry-level to $0.62/hr for dictation, representing 20x differential between lowest and highest tiers. **Model variants**: Different speech-to-text models with varying accuracy, language support (99+ languages), and feature sets, con costos que reflejan los trade-offs between accuracy y coverage. **Add-on features**: Keyterms prompting, domain-specific prompting, medical mode, y other specialized add-ons at additional cost that can increase base price 50-100%+. **Real-time vs. batch**: Real-time transcription typicalmente cuesta 2-3x más que batch processing equivalente, reflecting the engineering complexity de simultaneous speech processing. **Medical mode**: Optimized terminology recognition para healthcare conversations a $0.15/hr additional, pero el value proposition differs significantly entre models base. **Free tier**: Limited access para evaluation y light usage, con specific hour caps y feature restrictions that remain ambiguous, pudiendo llevar a under-provisioning o over-provisioning al transitar a planes pagados. **Voice agent tier**: Specialized pricing para conversational AI use cases, targeting aplicaciones que requieren voz natural y contexto maintainido.

**Frictions raised**: **3x cost differential**: Dictation a $0.62/hr vs entry-level a $0.03/hr representa 20x differential que creates significant cost friction para standard transcription needs. **Feature gating**: Keyterms prompting ($0.05/hr) y medical mode ($0.15/hr) add substantial cost on top of base tiers, creando tier separation rather than incremental feature enhancement. **Real-time premium**: Real-time a $0.30/hr es doble el costo de entry-level, making batch processing much more cost-efficient para la mayoría casos de transcripción. **Medical mode value discrepancy**: Mismo precio $0.15/hr en ambos modelos base, pero usuarios obtienen value diferente dependiendo de features incluidas. **Free tier ambiguity**: Limitations no clearly disclosed, creando uncertainty al evaluar boundaries between free y paid tiers.

## Actualización 2026-12-21
42 nuevos átomos del 20 de diciembre de 2026 (procesados en la refinery run de 2026-12-21) documentan Deepgram pricing y tiers de speech-to-text. Los átomos confirman la estructura de pricing por tiers: Base tier desde $0.03/hr con modelos variantes que ofrecen 99+ idiomas y features variables. Add-on features (keyterms prompting, domain-specific prompting, medical mode) pueden incrementar el precio base en 50-100%+. La diferencia real-time vs. batch persiste: la transcripción en tiempo real cuesta 2-3x más que batch processing equivalente. Medical mode a $0.15/hr muestra valor discrepancy dependiendo del modelo base. El free tier persigue ambiguity en sus limitations hour caps y feature restrictions, creating uncertainty en la transición a planes pagados. Voice agent tier pricing para casos de uso de IA conversacional. Se identifican fricciones principales: **3x cost differential** entre dictation ($0.62/hr) y entry-level ($0.03/hr) representa 20x differential para necesidades estándar; **feature gating** donde keyterms ($0.05/hr) y medical mode ($0.15/hr) añaden costo sustancial encima de tiers base, creando separation de tier más que enhancement incremental; **real-time premium** a $0.30/hr es el doble del costo de entry-level, making batch processing much more cost-efficient para la mayoría casos; **free tier ambiguity** donde limitations no están claramente disclosed, generando uncertainty en boundaries entre free y paid. Todos los átomos cumplen la regla mínima de 2 enlaces wikilink por átomo y referencian fuentes en sources/.
