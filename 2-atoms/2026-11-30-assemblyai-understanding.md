---
id: 2026-11-30-assemblyai-understanding
type: atom
certainty: tentative
sources: [sources/2026-11-30-assemblyai-pricing.md]
links: ["[[2026-11-30-assemblyai-realtime]]", "[[2026-11-30-assemblyai-dictation]]"]
---

## Claim
Speech Understanding API Guardrails LLM Gateway is AssemblyAI's speech understanding service that combines transcript retrieval with LLM-based guardrails, intent detection, and policy compliance checking for regulated conversation flows.

## Why It Matters
Speech Understanding extends beyond simple transcription to provide structured insights from spoken conversations, including detected intents, identified topics, flagged compliance violations (PII, profanity, regulated language), and adherence to custom guardrails. This is critical for enterprises in regulated industries (healthcare, finance, legal) where simply having a transcript is insufficient – the conversation must be analyzed for compliance, quality assurance, and actionable insights. The LLM Gateway component routes transcripts through configurable LLM models for classification, extraction, and summarization, while guardrails ensure output complies with organizational policies and regulatory requirements (HIPAA, GDPR, etc.). Pricing and add‑on feature availability (Keyterms Prompting, Medical Mode New, etc.) for the Speech Understanding service may differ from the base STT tiers, and users should verify whether the $0.05/hr Keyterms Prompting and $0.15/hr Medical Mode New pricing from pre‑recorded/Sync tiers extends to the understanding service.

## [FRICTION]
> [[2026-11-30-assemblyai-dictation]] (written 2026-11-30) notes that real‑time and Dictation API add‑on pricing is not clearly documented. The friction extends to Speech Understanding: whether Keyterms Prompting ($0.05/hr), Speaker Diarization ($0.02/hr), and Medical Mode New ($0.15/hr) from the pre‑recorded/Sync tiers are available or priced differently in the Speech Understanding service is unknown. Organizations in regulated industries need to know if Medical Mode New's medical‑terminology optimization extends to the LLM Gateway's analysis pipeline, and whether Keyterms Prompting's domain‑specific vocabulary improvement carries over to intent detection and compliance checking. Without clear pricing and feature mapping, teams may underestimate the total cost of a speech‑understanding workflow or discover post‑deployment that required guardrails or domain‑specific vocabularies incur additional fees.