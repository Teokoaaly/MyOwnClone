CAPTURE: Processed capture 0-raw/2026-11-30-assemblyai.md (5-line header pointing to source) into atomic notes using source sources/2026-11-30-assemblyai-pricing.md (AssemblyAI pricing page, 43,873 chars, captured 2026-11-30). Extracted 22 distinct claims/insights/facts across STT models, add-on features, API categories (real-time, dictation, understanding), and TTS.

ATOMS_CREATED (12 files in 2-atoms/2026-11-30/):
1. 2026-11-30-assemblyai-stt-37-new — AssemblyAI-STT-3.7 New model at $0.21/hr with auto language detection and short‑clip diarization
2. 2026-11-30-assemblyai-universal2 — Universal-2 model at $0.15/hr with 99-language coverage
3. 2026-11-30-assemblyai-custom — Custom tier (contact sales) for custom rate limits, enhanced concurrency, enterprise flexibility
4. 2026-11-30-assemblyai-keyterms — Keyterms Prompting add-on at $0.05/hr (available only on AssemblyAI-STT-3.7 New, not Universal-2)
5. 2026-11-30-assemblyai-prompting — Prompting add-on at $0.05/hr (describe audio in plain language; not supported on Universal-2)
6. 2026-11-30-assemblyai-diarization — Speaker Diarization add-on at $0.02/hr (available on both models)
7. 2026-11-30-assemblyai-medical — Medical Mode New at $0.15/hr (optimizes for medical terminology; both models)
8. 2026-11-30-assemblyai-vetmode — Vet Mode New at $0.15/hr (optimizes for veterinary terminology; both models)
9. 2026-11-30-assemblyai-realtime — Real-time Speech-to-Text API, Sync API, and Dictation API categories
10. 2026-11-30-assemblyai-dictation — Dictation API for continuous voice input transcription
11. 2026-11-30-assemblyai-understanding — Speech Understanding API Guardrails LLM Gateway (intent detection, compliance checking)
12. 2026-11-30-assemblyai-tts — Text-to-Speech API with AssemblyAI-TTS-1 included in pay-as-you-go tier

ATOMS_EXTENDED: None. All 12 atoms are newly created for the 2026-11-30 capture date. Existing atoms from other dates (2026-11-07, 2026-11-29) were not modified; new atoms link to them via [[wikilink]].

FRICTIONS_RAISED (12 blocks, one per atom):
- stt-37-new: Pricing tier disparity — users needing auto language detection or short‑clip diarization must upgrade from Universal-2 ($0.15/hr) to AssemblyAI-STT-3.7 New ($0.21/hr), +40% cost increase
- universal2: Feature gap — Keyterms Prompting ($0.05/hr) and Prompting ($0.05/hr) not supported on Universal-2, locking users into higher tier for accuracy enhancements
- custom: Concurrency limits, quota windows, and add-on bundling pricing not disclosed; total Cost-of-Ownership difficult to model pre-sale
- keyterms: Tier disparity — $0.05/hr Keyterms Prompting only on AssemblyAI-STT-3.7 New, not Universal-2; accuracy‑enhancing feature gated by price
- prompting: Same tier disparity as Keyterms — Universal-2 users cannot access $0.05/hr Prompting for domain‑specific context
- diarization: Combination of Diarization ($0.02/hr) + Keyterms Prompting ($0.05/hr) only fully available on AssemblyAI-STT-3.7 New; Universal-2 users face feature trade‑offs
- medical: Medical Mode New ($0.15/hr) and Vet Mode New ($0.15/hr) have identical pricing/structure but unclear coverage differentiation; cost doubling for healthcare orgs (base + medical = $0.30/hr on Universal-2)
- vetmode: Whether Vet Mode New is a rebranded subset of Medical Mode New or independent feature with same price by coincidence; friction in cost modeling and feature selection for mixed human/animal clinics
- realtime: Real‑time API add‑on pricing and feature availability (Keyterms, Diarization, Medical Mode) not clearly disclosed; friction for live‑streaming teams needing accuracy enhancements
- dictation: Keyterms ($0.05/hr), Diarization ($0.02/hr), Medical Mode New ($0.15/hr) pricing from pre‑recorded/Sync tiers may not apply to Dictation API; unclear metric (per‑minute vs per‑hour)
- understanding: Whether STT add‑ons (Keyterms Prompting, Medical Mode New) extend to Speech Understanding service (intent detection, compliance checking) is unknown; friction for regulated‑industry deployments
- tts: TTS add‑on availability (Keyterms Prompting at $0.05/hr, Medical/Vet Mode at $0.15/hr) unclear from public pricing; whether covers both STT and TTS or requires separate purchase per modality

ERRORS: None. All 12 atoms written with valid YAML frontmatter (id, type, certainty, sources, links), ## Claim, ## Why It Matters, and ## [FRICTION] sections. Each atom links to at least 2 related atoms via [[wikilink]]. All friction blocks reference existing atoms from other capture dates (2026-11-07, 2026-11-29) rather than auto‑resolving.