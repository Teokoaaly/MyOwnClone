---
id: 2026-12-13-deepgram-billing-per-second
type: atom
certainty: solid
sources: [sources/2026-12-13-deepgram-pricing.md]
links: ["[[2026-12-02-deepgram-facturacion-por-segundo]]", "[[2026-12-07-deepgram-billing-second]]"]
---

## Claim

**Deepgram bills per second of processed audio with no minimum duration and no rounding up.** A 14-second file bills as exactly 14 seconds. This applies across all products (STT, TTS, Voice Agent). No block-based rounding means even very short queries are billed accurately.

## Why It Matters

Per-second billing is a significant cost advantage over competitors who may round to the nearest minute or apply minimum durations. For applications with many short interactions (voice commands, quick dictations), this can reduce costs by 30-50% compared to minute-based billing with minimums. The no-minimum policy also removes barriers for prototyping and early-stage development.

## [FRICTION]

> (No friction — billing model is consistent with all prior captures and the FAQ explanation.)