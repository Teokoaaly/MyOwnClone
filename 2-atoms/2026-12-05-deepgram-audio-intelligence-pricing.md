---
id: 2026-12-05-deepgram-audio-intelligence-pricing
type: atom
certainty: solid
sources: [sources/2026-12-05-deepgram-pricing.md]
links: ["[[2026-12-05-deepgram-stt-pricing]]", "[[2026-12-05-deepgram-voice-agent]]", "[[2026-12-04-deepgram-audio-intelligence-pricing]]"]
---
## Claim

Deepgram Audio Intelligence pricing for 2026-12-05:
- **Summarization**: $0.0003/1k input tokens / $0.0006/1k output tokens (Pay as you go), $0.00024/1k input / $0.00048/1k output (Growth)
- **Topic Detection**: $0.0003/1k input tokens / $0.0006/1k output tokens (Pay as you go), $0.00024/1k input / $0.00048/1k output (Growth)
- **Sentiment Analysis**: $0.0003/1k input tokens / $0.0006/1k output tokens (Pay as you go), $0.00024/1k input / $0.00048/1k output (Growth)
- **Intent Recognition**: $0.0003/1k input tokens / $0.0006/1k output tokens (Pay as you go), $0.00024/1k input / $0.00048/1k output (Growth)
- **Custom**: Contact sales only

Audio Intelligence features are billed per 1,000 input and output tokens in addition to transcription costs. They run on purpose-built small language models rather than a general-purpose LLM, which is why the per-unit cost is low.

## Why It Matters

The uniform pricing across all four Audio Intelligence features ($0.0003/1k in / $0.0006/1k out on Pay as you go; $0.00024/1k in / $0.00048/1k out on Growth) simplifies cost modeling — any combination of summarization, topic detection, sentiment analysis, or intent recognition costs the same per token. The 20% Growth discount on both input and output tokens makes annual pre-paid credits attractive for applications that heavily use these features. Since these features run on small purpose-built SLMs rather than general-purpose LLMs, the cost per token is very low compared to calling a general LLM API for the same tasks, making them accessible for augmenting transcribed audio with structured insights. The per-1k-token billing aligns with the STT billing granularity, allowing straightforward total cost calculation when combined with transcription costs.

## [FRICTION]

> [[2026-12-04-deepgram-audio-intelligence-pricing]] (if exists) may contain different token pricing from an earlier capture period. The uniform $0.0003/1k in / $0.0006/1k out pattern across all four features on Pay as you go, and the consistent 20% Growth discount, may represent either stable pricing, a recent recalculation, or a different capture snapshot. Both cannot reflect current rates simultaneously without one being based on stale information — marked for human judgment on rate reconciliation.

> Any prior atom listing different per-1k-token rates for Audio Intelligence features from before the 2026-12-05 capture constitutes a friction point requiring human judgment, not auto-resolution. The fact that all four features share identical pricing suggests a deliberate pricing model rather than individual feature adjustments.

> The note that these features "run on purpose-built small language models rather than a general-purpose LLM" is consistent across captures and does not constitute friction. Any prior atom contradicting this characterization would be a factual dispute, not a pricing friction.