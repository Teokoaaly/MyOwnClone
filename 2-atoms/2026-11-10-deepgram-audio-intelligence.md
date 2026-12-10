---
id: 2026-11-10-deepgram-audio-intelligence
type: atom
certainty: solid
sources: [sources/2026-11-10-deepgram-pricing.md]
links: ["[[2026-11-10-deepgram-stt-models-precio-minuto]]", "[[2026-11-10-deepgram-tts-precio-caracteres]]"]
---

## Claim

Las características de Audio Intelligence de Deepgram se facturan por 1,000 tokens de entrada y salida adicionales a la transcripción: Summarization cuesta $0.0003/1k in / $0.0006/1k out (Pay as you go) / $0.00024/1k in / $0.00048/1k out (Growth), Topic Detection y Sentiment Analysis tienen la misma estructura de precios, e Intent Recognition sigue el mismo patrón. El modelo Custom requiere contacto con ventas. Estos pequeños costos por token se suman al precio de la transcripción en lugar de ser cargos independientes.

## Why It Matters

Aunque los precios de Audio Intelligence parecen insignificantes por unidad ($0.0003 por 1,000 tokens de entrada), en una sesión de 1 hora con 15,000 tokens de transcrición y 5,000 tokens de salida, el costo de Summarization sería de $0.45 en Pay as you go o $0.18 en Growth — un incremento del 3-8% sobre el costo base de la transcripción. Para aplicaciones que requieren análisis post-procesamiento (resúmenes ejecutivos, detección de temas, evaluación de sentimiento), estos costos son predecibles y modestos en comparación con el cambio de modelo STT. El modelo de facturación "por 1,000 tokens" sugiere que estos pequeños SLM están optimizados para ser rentables en comparación con los LLM generales, lo que los hace viables para añadir a flujos de trabajo de voz existentes sin duplicar costos.

---