---
id: 2026-11-30-assemblyai-realtime
type: atom
certainty: tentative
sources: [sources/2026-11-30-assemblyai-pricing.md]
links: ["[[2026-11-30-assemblyai-universal2]]", "[[2026-11-30-assemblyai-dictation]]"]
---

## Claim
Real-time Speech-to-Text API, Sync Speech-to-Text API, and Dictation API are AssemblyAI's real-time transcription offerings, designed for low-latency streaming use cases where audio is processed as it is generated rather than after file completion.

## Why It Matters
Real-time transcription enables live captioning, virtual assistant interactions, and real-time decision support in scenarios where even a few seconds of latency are unacceptable. The Sync and Dictation APIs cater to slightly different user patterns – Sync for shorter, on‑demand transcription bursts and Dictation for continuous voice input. Pricing and add-on availability (Keyterms, Diarization, Medical/Vet modes) for real-time APIs may differ from the pre‑recorded/Sync tiers, and users should verify feature parity before committing to a real‑time workflow. Real-time APIs are particularly valuable for voice AI agents, live meeting captioning, and hands‑free operation contexts where immediate transcript availability is a functional requirement, not a convenience.

## [FRICTION]
> [[2026-11-30-assemblyai-dictation]] (written 2026-11-30) notes that the Dictation API is one of three real‑time offering categories, but public pricing documentation primarily details pre‑recorded/Sync tier add‑on pricing ($0.02/hr Diarization, $0.05/hr Keyterms, $0.15/hr Medical/Vet). Real‑time API add‑on pricing and feature availability are not clearly disclosed, creating friction for teams that need Keyterms Prompting or Medical Mode New in a live streaming context. If these features are unavailable or priced differently for real‑time use, users building voice AI agents or live captioning systems may face unexpected costs or have to redesign their pipelines to separate pre‑recorded and real‑time transcription workloads.