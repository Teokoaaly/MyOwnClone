---
id: 2026-11-30-deepgram-audio-intelligence-pricing
type: atom
certainty: solid
sources: [sources/2026-11-30-deepgram-pricing.md]
links: ["[[2026-11-30-deepgram-concurrency-limits]]", "[[2026-1031-deepgram-growth-4000-anuales-y-sobreconsumo-10]]"]
---

## Claim

Deepgram Audio Intelligence features (Summarization, Topic Detection, Sentiment Analysis, Intent Recognition) are billed per 1,000 input and output tokens in addition to base transcription rates. These features run on purpose-built small language models rather than general-purpose LLMs, which keeps per-unit costs low: $0.0003/1k input/$0.0006/1k output (Pay as you go) and $0.00024/1k input/$0.00048/1k output (Growth).

## Why It Matters

Audio Intelligence adds conversational insights to transcripts without the cost of general-purpose LLMs. The per-token pricing makes it predictable for high-volume workflows, though the Growth plan offers 20% lower effective rates. Because these features use specialized SLMs, they may have different capability boundaries than full LLM reasoning — a consideration for applications needing nuanced analysis. The low per-unit cost encourages experimentation with insight extraction, but token volume should be monitored in long-form audio scenarios.

---