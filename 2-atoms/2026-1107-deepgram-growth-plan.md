---
id: 2026-1107-deepgram-growth-plan
type: atom
certainty: solid
sources: [sources/2026-11-07-deepgram-pricing.md]
links: ["[[2026-1107-deepgram-free-credit]]", "[[2026-1107-deepgram-stt-rates]]"]
---

## Claim
The Deepgram Growth plan requires a $4,000+/year minimum pre-paid annual credit commitment. It provides up to 20% savings versus Pay as you go billing and includes higher streaming concurrency (225 concurrent connections vs 150 on Pay as you go).

## Why It Matters
The Growth plan represents a middle tier between the no-commitment Pay as you go and custom Enterprise pricing. The 20% discount and concurrency boost make it suitable for growing applications that have predictable baseline usage but don't yet warrant a custom Enterprise contract.

## [FRICTION]
> [[2026-11-30-deepgram-overextension-policy]] (escrita hoy) describe el policy de sobreconsumo de Growth: exceder los créditos factura al rate de Growth +10%, cobrado semanalmente los lunes del semana posterior. Sin tarjeta en archivo, los requests retornan 402. Esto introduce fricción: el annuncio de "ahorro hasta 20%" choca con el costo real cuando se sobrepasa el commitment, que puede acercarse al costó total de Pay as you go si el consumo es intermitente o variable. Ambas no pueden ser completamente correctas para todos los patrones de uso. Marcado para juicio humano, no auto-resuelto.
> [[2026-1105-lambda-los-precios-de-instances-suben-entre-13-y-15-por-ciento-no-un-dolar-uniforme]] (escrita hace ~2 semanas) afirma que los precios de Lambda suben entre 13-15% sin un incremento uniforme de $1 por GPU. Este átomo presume que Deepgram Growth escala con commits de $4K+/year mientras que Lambda escala por porcentajes sobre tarifas existentes — ambos son modelos de precios por compromiso pero con mecanismos de ajuste distintos que pueden no ser comparables directamente. Ambas no pueden ser completamente correctas en un contexto de comparación de costo total. Marcado para juicio humano, no auto-resuelto.