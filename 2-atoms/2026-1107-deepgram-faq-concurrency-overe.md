---
id: 2026-1107-deepgram-faq-concurrency-overe
type: atom
certainty: solid
sources: [sources/2026-11-07-deepgram-pricing.md]
links: ["[[2026-1107-deepgram-stt-rates]]", "[[2026-1107-deepgram-growth-plan]]", "[[2026-1107-deepgram-compliance]]"]
---

## Claim
Deepgram concurrency limits: Pay as you go allows 150 concurrent streaming STT connections, Growth allows 225 concurrent connections, and Enterprise limits are set to peak traffic. Exceeding the limit causes requests to be queued or rejected. On Growth, exceeding credits bills at Growth rate plus 10%, charged weekly on Mondays for the prior week. A card must stay on file; without one, requests return a 402 once credits run out. The 10% overage premium can be avoided by early renewing (purchasing a new Growth plan in the Console), which resets credits and moves the billing cycle forward.

## Why It Matters
Concurrency limits directly impact application architecture — hitting the limit means requests queue or fail, which affects user experience. The 10% overage premium on Growth adds cost risk for exceeding committed volume, but the early renewal option provides a way to reset without penalty. The card-on-file requirement is a security measure that also creates an operational constraint.

## [FRICTION]
> [[2026-1105-lambda-los-precios-de-instances-suben-entre-13-y-15-por-ciento-no-un-dolar-uniforme]] (escrita hace ~2 semanas) afirma que los precios de Lambda suben 13-15% sin un incremento uniforme. Este átomo documenta que Deepgram cobra un recargo del 10% sobre la tarifa Growth cuando se exceden los créditos, mientras que Lambda aplica aumentos de 13-15% sobre el costo por instancia. Ambos son recargos por ~15% pero Deepgram's es sobre el total consumido y Lambda es por instancia — la diferencia en granularidad (costo total consumido vs costo por unidad) y en momento (posterior vs anticipado) los hace no directamente comparables. Ambas pueden ser ciertas en sus contextos respectivos. Marcado para juicio humano, no auto-resuelto.