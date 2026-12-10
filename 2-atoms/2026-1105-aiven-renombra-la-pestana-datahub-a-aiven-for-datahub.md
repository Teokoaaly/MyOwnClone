---
id: 2026-1105-aiven-renombra-la-pestana-datahub-a-aiven-for-datahub
type: atom
certainty: tentative
sources: [sources/2026-11-05-aiven-pricing.md]
links: ["[[2026-1102-aiven-valkey-y-opensearch-tambien-tienen-plan-gratuito]]", "[[2026-1101-aiven-runtime-pasa-a-facturacion-por-uso-con-egreso-de-red]]", "[[2026-1105-aiven-precios-sla-y-regiones-identicos-por-sexta-captura-consecutiva]]"]
---

## Claim
La barra de pestañas de producto de `aiven.io/pricing` cambia de etiqueta en la sexta captura: el enlace que hasta el 2026-11-04 se leía **"Aiven DataHub"** aparece el 2026-11-05 como **"Aiven for DataHub"**, mientras el destino del enlace sigue siendo el mismo (`https://aiven.io/pricing/datahub`) y se mantiene la insignia **"New"** pegada a ese enlace, igual que en "Aiven Runtime". Es la **única diferencia de texto** entre las capturas del 11-04 y del 11-05 (`word_count` 2581 → 2582: exactamente una palabra añadida, "for"). El resto de la lista de pestañas es idéntico: PostgreSQL®, MySQL, Valkey™, OpenSearch®, Apache Kafka®, Apache Kafka® Connect, Apache Kafka® MirrorMaker 2, ClickHouse®, DataHub, Runtime, Metrics y Grafana®.

## Why It Matters
Es un **cambio de nomenclatura de producto en la navegación, no un cambio de precios**: Aiven pasa de nombrar el producto como "Aiven DataHub" (prefijo de marca) a "Aiven for DataHub" (prefijo de marca + "for"), que es la fórmula con la que ya se presenta "Aiven Runtime" y con la que Aiven presenta sus servicios en las FAQ ("Aiven bundles... a single hourly rate", "Aiven gives you Kafka, PostgreSQL, OpenSearch, ClickHouse, Valkey, and more under one platform"). El URL que sirve la página de precios **no cambia** (`/pricing/datahub`), de modo que el vault no puede inferir de la URL el nombre comercial vigente: hay que leer el texto renderizado. La consecuencia práctica para el vault es pequeña pero real: la lista de productos de la oferta (doce pestañas, de las cuales solo PostgreSQL tiene tabla de precios detallada) sigue siendo la que documenta [[2026-1102-aiven-valkey-y-opensearch-tambien-tienen-plan-gratuito]], y este es el primer indicio de que **DataHub y Runtime son los dos productos "nuevos" de la plataforma** — coherente con que Runtime sea el único con facturación en transición documentada en [[2026-1101-aiven-runtime-pasa-a-facturacion-por-uso-con-egreso-de-red]]. La captura es, en lo demás, una repetición exacta de precios y SLA: ver [[2026-1105-aiven-precios-sla-y-regiones-identicos-por-sexta-captura-consecutiva]].

## [FRICTION]
> [[2026-1102-aiven-valkey-y-opensearch-tambien-tienen-plan-gratuito]] enumera literalmente la lista de pestañas de producto como "…ClickHouse, **Aiven DataHub**, Runtime, Metrics y Grafana". La captura del 2026-11-05 demuestra que esa etiqueta es ya inexacta: la pestaña se llama **"Aiven for DataHub"**. Ambas no pueden ser simultáneamente correctas como descripción del nombre vigente del producto — o el átomo viejo queda desactualizado por un cambio de branding real, o el texto renderizado fluctuó durante un día. Marcado para juicio humano, no auto-resuelto.
