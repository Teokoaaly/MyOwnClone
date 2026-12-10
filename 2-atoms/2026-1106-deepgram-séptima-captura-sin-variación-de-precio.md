---
id: 2026-1106-deepgram-séptima-captura-sin-variación-de-precio
type: atom
certainty: solid
sources:
  - sources/2026-11-06-deepgram-pricing.md
  - sources/2026-11-05-deepgram-pricing.md
  - sources/2026-11-04-deepgram-pricing.md
  - sources/2026-11-01-deepgram-pricing.md
  - sources/2026-10-31-deepgram-pricing.md
links:
  - "[[2026-1105-deepgram-sexta-captura-con-precio-identico-a-la-cuarta]]"
  - "[[2026-1103-deepgram-precios-estables-en-cuatro-capturas-consecutivas]]"
---

## Claim

La captura de `deepgram.com/pricing` del **2026-11-06 no tiene variaciones de precio**: todas las tarifas de STT, TTS, Voice Agent y Audio Intelligence son idénticas a las de las capturas previas (11-01, 11-02, 11-04, 11-05), confiriendo estabilidad en siete corridas consecutivas (10-31, 11-01, 11-02, 11-03, 11-04, 11-05, 11-06).

## Why It Matters

Confirma por séptima vez que la lista de Deepgram es **dato citable y estable**: la única diferencia entre esta captura y la anterior es de instrumentación del pipeline (dos bytes de espacio en blanco, sin tocar una sola cifra ni una sola palabra de la página). El valor operativo es de **trazabilidad**: con la captura del 11-06 se puede afirmar que el "renderizado completo" (variante A) continúa siendo el estado normal y no un accidental, y que la cadena de estabilidad de cifras se extiende a siete capturas consecutivas, comparable directamente con la referencia canónica del 11-01 que [[2026-1104-deepgram-renderizado-completo-restaurado-identico-al-11-01]] declaró canónica. Las fricciones heredadas (el pre-recorded sin cifra, el "up to 20%" que no alcanza el 20 %, el conmutador por hora que nunca renderiza columna por hora) siguen sin resolverse: no es que esta captura las omitiera, es que la página no las publica.

## [FRICTION]

> [[2026-1105-deepgram-sexta-captura-con-precio-identico-a-la-cuarta]] (escrita hace 1 día) ya observó que el cuerpo es idéntico byte a byte al de 11-04, y el presente átomo refuerza ese hallazgo extendiéndolo a siete capturas. Queda demostrado que la variabilidad es puramente del serializador/extracter, no de la página web: el mismo URL entrega el mismo contenido estructurado durante todo el periodo de siete capturas, y los únicos cambios observables son de formato (variantes A/B/C del extractor), no de precios ni de disposición de tablas.