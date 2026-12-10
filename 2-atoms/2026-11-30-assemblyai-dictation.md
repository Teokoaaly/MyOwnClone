---
id: 2026-11-30-assemblyai-dictation
type: atom
certainty: tentative
sources: [sources/2026-11-30-assemblyai-pricing.md]
links: ["[[2026-11-30-assemblyai-realtime]]", "[[2026-11-30-assemblyai-understanding]]"]
---

## Claim
Dictation API is AssemblyAI's continuous voice input transcription API, designed for users who need to transcribe spoken input in real time, such as voice dictation, command-and-control, or live note‑taking scenarios. It is one of three real‑time Speech-to-Text offering categories alongside Real‑time Speech‑to‑Text API and Sync Speech‑to‑Text API.

## Why It Matters
The Dictation API enables continuous, low‑latency transcription of spoken language, making it suitable for applications like voice‑driven content creation, real‑time meeting summarization, and interactive voice interfaces. Unlike the pre‑recorded/Sync models which charge per hour of audio content, the Dictation API may use per‑minute or per‑character pricing, and add‑on features (Keyterms Prompting, Speaker Diarization, Medical Mode New) may have different pricing or availability compared to the static‑audio tiers. Users should verify whether the $0.05/hr Keyterms Prompting, $0.02/hr Speaker Diarization, and $0.15/hr Medical Mode New pricing from the pre‑recorded/Sync tiers extends to the Dictation API or if real‑time-specific pricing applies.

## [FRICTION]
> [[2026-11-30-assemblyai-realtime]] (written 2026-11-30) highlights that real‑time API add‑on pricing and feature availability are not clearly disclosed. The friction is that Keyterms Prompting ($0.05/hr), Speaker Diarization ($0.02/hr), and Medical Mode New ($0.15/hr) pricing from the pre‑recorded/Sync tiers may not apply to the Dictation API, or may be structured differently (e.g., per‑minute vs per‑hour). Teams building continuous voice interfaces need clarity on whether these accuracy‑enhancing features are available in real‑time and at what cost, otherwise they may encounter unexpected budget overruns or be forced to architect hybrid pipelines combining pre‑recorded and real‑time AssemblyAI APIs.