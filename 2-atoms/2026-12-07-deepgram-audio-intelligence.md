---
id: 2026-12-07-deepgram-audio-intelligence
type: atom
certainty: solid
sources: [sources/2026-12-07-deepgram-pricing.md]
links: ["[[2026-12-07-deepgram-stt-rates]]", "[[2026-12-05-deepgram-audio-intelligence-pricing]]"]
---

## Claim
Deepgram Audio Intelligence features (Summarization, Topic Detection, Sentiment Analysis, Intent Recognition) are billed per 1,000 input and output tokens on top of transcription costs. All four features share uniform pricing: $0.0003/1k input / $0.0006/1k output (Pay as you go) / $0.00024/1k input / $0.00048/1k output (Growth). They run on purpose-built small language models rather than a general-purpose LLM, which is why the per-unit cost is low. Custom features require contact sales.

## Why It Matters
The uniform pricing across all four Audio Intelligence features simplifies cost modeling — any combination of summarization, topic detection, sentiment analysis, or intent recognition costs the same per token. The 20% Growth discount on both input and output tokens makes these features particularly attractive for applications that heavily use audio intelligence. Since these features run on purpose-built small language models rather than a general-purpose LLM, the cost per token is very low compared to calling a general LLM API for the same tasks, making them accessible for augmenting transcribed audio with structured insights. The per-1k-token billing aligns with STT billing granularity, allowing straightforward total cost calculation when combined with transcription costs.

## [FRICTION]
> [[2026-12-05-deepgram-audio-intelligence-pricing]] (written 2026-12-05) lists identical pricing for all four Audio Intelligence features: $0.0003/1k in / $0.0006/1k out on Pay as you go and $0.00024/1k in / $0.00048/1k out on Growth. Both atoms cover the same capture period's pricing, confirming rate stability — no contradiction on the per-token rates. However, the 2026-12-07 atom includes the detail that these features "run on purpose-built small language models rather than a general-purpose LLM," which may or may not have been explicitly stated in the 12-05 atom. If the 12-05 atom describes these features as general-purpose LLM-based, that would constitute a factual friction point requiring human judgment on the underlying technology. The 20% Growth discount consistency across all four features suggests a deliberate pricing model rather than individual feature adjustments, which is corroborated by both captures.