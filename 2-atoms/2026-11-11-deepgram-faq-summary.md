---
id: 2026-11-11-deepgram-faq-summary
type: atom
certainty: solid
sources: [sources/2026-11-11-deepgram-pricing.md]
links: ["[[2026-11-11-deepgram-stt-rates]]", "[[2026-11-11-deepgram-plan-comparison]]"]
--

## Claim

The Deepgram pricing FAQ captures eight common questions and answers: (1) STT cost per hour — Monolingual streaming $0.46/hr (Pay as you go) / $0.39/hr (Growth), Multilingual $0.55/hr (Nova-3) / $0.47/hr (Flux); pre-recorded runs lower. (2) Pay as you go vs Growth difference — Pay as you go has no commitment and bills against credits as you use them; Growth starts at $4,000/year in pre-paid annual credits for up to 20% off and higher streaming concurrency. (3) $200 free credit covers roughly 43,000 minutes / 700 hours of Nova-3 transcription; it does not expire and no credit card is required to start. (4) Voice Agent pricing — Billed per minute of WebSocket connection time; one rate covers STT, managed language model, and TTS; bringing your own LLM or TTS moves to a lower tier. (5) TTS billing — Per 1,000 characters of input text; rates differ by model and plan; Flux TTS: $1 in credits covers $1 spent up to $500 through Dec. 31, 2026. (6) Silence/minimum duration charging — No charge for silence; billing per second of processed audio, no minimum duration, no rounding up. (7) Audio Intelligence extra cost — Yes, billed per 1,000 input and output tokens on top of transcription; runs on purpose-built small LLM models, which is why per-unit cost is low. (8) Exceeding concurrency limit — Requests beyond limit are queued or rejected; Pay as you go allows 150 concurrent streaming STT connections, Growth 225; Enterprise limits set to peak traffic.

## Why It Matters

The FAQ provides a consolidated reference for the most common pricing questions, reducing the need to navigate the full pricing page. Key takeaways: per-second billing (no rounding, no silence charges), plan-dependent concurrency limits, the $200 free credit never expires, and Audio Intelligence adds modest incremental cost. The 10% overage premium on Growth and the card requirement create operational friction for production workloads that may exceed credits.

## [FRICTION]

> [[2026-11-10-deepgram-faq-hourly-rate]] (written yesterday) reports the same hourly rates for STT ("Monolingual streaming is $0.46 an hour on Pay as you go, for either Nova-3 or Flux STT, and $0.39 on Growth. Multilingual is $0.55 for Nova-3 and $0.47 for Flux STT. Pre-recorded runs lower.") and the same plan differences. This 11-11 capture adds the pre-recorded rate clarification and the concurrency limit details (150 vs 225) that were not in the 11-10 hourly-rate atom. The hourly rate values match exactly, so there is no factual friction. The additional concurrency and pre-recorded detail in 11-11 is supplementary information that fills gaps in 11-10's summary, but a human should verify whether the pre-recorded rate difference is model-dependent rather than auto-resolving.