---
id: 2026-11-30-assemblyai-tts
type: atom
certainty: solid
sources: [sources/2026-11-30-assemblyai-pricing.md]
links: ["[[2026-11-30-assemblyai-universal2]]", "[[2026-11-30-assemblyai-keyterms]]"]
---

## Claim
Text-to-Speech API with AssemblyAI-TTS-1 is AssemblyAI's first text-to-speech model, built for voice agents on live calls. It sounds natural, responds fast, and keeps callers on the line. TTS is included in the pay-as-you-go tier – no additional per‑hour fee beyond the base model cost.

## Why It Matters
AssemblyAI-TTS-1 fills the missing piece of the voice AI stack: while AssemblyAI's STT models transcribe spoken audio with high accuracy, TTS generates natural‑sounding spoken response audio for voice agents, interactive voice response systems, and AI‑driven phone calls. Being included in the pay‑as‑you‑go tier at no additional hourly cost lowers the barrier to building full-duplex voice agents that both understand and speak. The model is optimized for live call scenarios where low latency and natural speech patterns are essential for keeping callers engaged and reducing drop‑off rates. TTS add‑ons (Keyterms Prompting at $0.05/hr, Medical Mode New at $0.15/hr, Vet Mode New at $0.15/hr) may be available to improve domain‑specific voice quality, but base TTS inclusion makes AssemblyAI competitive with dedicated TTS providers that charge separate per‑character or per‑minute fees.

## [FRICTION]
> [[2026-11-30-assemblyai-keyterms]] (written 2026-11-30) notes that Keyterms Prompting ($0.05/hr) is available for STT but its availability for TTS is unclear from the public pricing page. The friction is whether TTS Keyterms Prompting, if available, would follow the same $0.05/hr hourly model as STT Keyterms Prompting, or use a different pricing metric (per‑character, per‑generated‑second, etc.). Additionally, Medical Mode New ($0.15/hr) and Vet Mode New ($0.15/hr) are documented under both STT and TTS sections, but it is unclear whether these are the same add‑on features applied to the TTS model or TTS‑specific optimizations. Users building voice agents that need both STT domain‑specific vocabulary (via Keyterms Prompting) and domain‑optimized TTS (via Medical/Vet Mode) may face uncertainty about whether they need to purchase separate add‑ons for each modality or if a single add‑on covers both STT and TTS.