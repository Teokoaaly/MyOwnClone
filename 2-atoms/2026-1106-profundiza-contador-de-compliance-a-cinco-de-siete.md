---
id: 2026-1106-profundiza-contador-de-compliance-a-cinco-de-siete
type: atom
certainty: solid
sources:
  - sources/2026-11-06-deepgram-pricing.md
  - sources/2026-11-05-deepgram-pricing.md
  - sources/2026-11-04-deepgram-pricing.md
  - sources/2026-11-02-deepgram-pricing.md
  - sources/2026-11-01-deepgram-pricing.md
  - sources/2026-10-31-deepgram-pricing.md
links:
  - "[[2026-1105-deepgram-el-bloque-de-compliance-aparece-en-cuatro-de-seis-capturas]]"
  - "[[2026-1105-deepgram-la-formulacion-de-la-faq-distingue-las-dos-familias-de-render]]"
---

## Claim

Con la séptima captura, el bloque "Sweating compliance, so you don't have to" **aparece en 5 de las 7 capturas** de `deepgram.com/pricing` (11-01, 11-02, 11-04, 11-05, 11-06), mientras que está ausente en 10-31 y 11-03 — los dos renders "reducedidos" (B y C). El patrón persiste: el bloque de compliance no está ausente de la web, sino que desaparece del render del extractor en las variantes reducidas, y el hostname `api.eu.deepgram.com` es re-verificable únicamente en las capturas completas (variante A).

## Why It Matters

Actualiza el recuento operativo de **4 de 6 a 5 de 7** capturas con bloque de compliance. El patrón de render familias se mantiene: las variantes A (11-01, 11-02, 11-04, 11-05, 11-06) incluyen el bloque de compliance con el hostname explícito `api.eu.deepgram.com` y las cinco tarjetas de compliance (SOC 2 Type 1 & Type 2, HIPAA, CCPA, PCI), mientras que las variantes B/C (10-31, 11-03) lo eliminan junto con las imágenes, enlaces de navegación y el conmutador de planes `## Pay as you go`/`- Pay as you go`. Esta séptima captura refuerza la regla derivada en [[2026-1105-deepgram-el-bloque-de-compliance-aparece-en-cuatro-de-seis-capturas]]: la canonicidad del hostname UE depende de capturar la variante A, y el dato no está refutado en las variantes B/C, simplemente no se renderiza.

## [FRICTION]

> [[2026-1105-deepgram-la-formulacion-de-la-faq-distingue-las-dos-familias-de-render]] (escrita hace 1 día) ya estableció que las dos cabeceras de FAQ ("How does overage work on Growth?" y "How is multichannel audio billed?") son un discriminante perfecto de la familia de render. La presente nota presiona esa creencia porque **la captura 11-06 cae exactamente en el grupo A**, repitiendo la formulación del 11-01, 11-02 y 11-04, lo que confirma que la partición por FAQ coincide con la partición por nivel de detalle del render en 5 de 7 capturas. Queda demostrado que la FAQ no oscila de forma independiente en la web, sino que su redacción es un artefacto consistente del modo de extracción: cada familia de render tiene su propia redacción de FAQ, y no hay un solo contraejemplo en siete capturas.