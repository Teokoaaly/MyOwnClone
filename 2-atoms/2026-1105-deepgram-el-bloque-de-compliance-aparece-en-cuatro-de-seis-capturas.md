---
id: 2026-1105-deepgram-el-bloque-de-compliance-aparece-en-cuatro-de-seis-capturas
type: atom
certainty: solid
sources: [sources/2026-11-05-deepgram-pricing.md, sources/2026-11-04-deepgram-pricing.md, sources/2026-11-03-deepgram-pricing.md, sources/2026-11-02-deepgram-pricing.md, sources/2026-11-01-deepgram-pricing.md, sources/2026-10-31-deepgram-pricing.md]
links: ["[[2026-1104-deepgram-bloque-de-compliance-solo-en-tres-de-cinco-capturas]]", "[[2026-1101-deepgram-enterprise-selfhost-nvidia-y-endpoint-eu]]", "[[2026-1104-deepgram-renderizado-completo-restaurado-identico-al-11-01]]"]
---

## Claim
Con la sexta captura, el bloque "Sweating compliance, so you don't have to" **aparece en 4 de las 6 capturas de `deepgram.com/pricing`**: 10-31, 11-01, 11-02, 11-03, 11-04 y 11-05. Está presente en 11-01, 11-02, 11-04 y **11-05**, y ausente en 10-31 y 11-03 — los dos renders "reducidos" (B y C). La captura del 11-05 lo renderiza **íntegro y con el hostname explícito** `api.eu.deepgram.com` ("GDPR Ready & EU Data Residency ... a dedicated EU endpoint to ensure data processing stays within the European Union (api.eu.deepgram.com)"), junto con las tarjetas SOC 2 Type 1 & Type 2 Certified, HIPAA Compliant, CCPA Compliant, PCI Compliant y la sección "How we protect voice data". La FAQ, por su parte, lista los mismos estándares en todas las capturas: "SOC 2 Type 1 and Type 2, HIPAA with a BAA for Enterprise, GDPR with an EU endpoint, CCPA, and PCI. FIPS 140-3 images are available for self-hosted deployments".

## Why It Matters
La sexta captura **consolida la regla operativa** que [[2026-1104-deepgram-bloque-de-compliance-solo-en-tres-de-cinco-capturas]] dejó abierta: el bloque de compliance no aparece ni desaparece de la web, sino que aparece y desaparece **del render del extractor**, y el patrón es 4 de 6 a favor de la variante completa. La consecuencia práctica es que el hostname `api.eu.deepgram.com` —el único dato de residencia de datos en la UE que el vault puede citar— es ahora **re-verificable por cuarta vez** con fuentes independientes (11-01, 11-02, 11-04, 11-05), lo que refuerza la comparación con la infraestructura UE del vault recogida en [[2026-1101-deepgram-enterprise-selfhost-nvidia-y-endpoint-eu]]: el endpoint UE está disponible en la nube sin GPUs, mientras que el self-hosted con NVIDIA sigue siendo exclusivo de Enterprise. Y la sexta captura vuelve a ser **idéntica al 11-01 en el cuerpo**, como ya happening en [[2026-1104-deepgram-renderizado-completo-restaurado-identico-al-11-01]], lo que refuerza que el 11-03 y el 10-31 son la anomalía y no la norma.

## Actualización 2026-11-05
El átomo [[2026-1104-deepgram-bloque-de-compliance-solo-en-tres-de-cinco-capturas]] contabiliza "3 de las 5 capturas" (11-01, 11-02, 11-04). Con la sexta captura el recuento pasa a **4 de 6**: el bloque está presente en el 11-05, con el hostname `api.eu.deepgram.com` y las cinco tarjetas de compliance íntegras. El patrón "B y C = renders sin compliance" no cambia: el 11-05 pertenece a la variante A, la primera vez que la variante completa reaparece tras dos capturas en la misma forma.
