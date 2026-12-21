# Brightdata Pricing and Dataset Features

*Last updated: 2026-12-03*

## Overview
Brightdata ofrece una completa suite de servicios de recopilación de datos e proxies para IA y machine learning workflows. El servicio abarca desde pools de IPs residenciales hasta datasets, scrapers, y proxy infrastructure. Pricing está estructurado across múltiples tiers from free to enterprise, con per-unit costs variando significativamente por feature type y volume. La decimocuarta ronda de captura (2026-12-02) añade 5 nuevos átomos al vault.

## Key Ideas
- **Free tier**: $0 available, provides limited access to core features for prototyping
- **Residential IP pools**: Largest pool con 57M+ IPs across 195 countries; geography-specific pools available (e.g., US, EU, Asia); pricing varía por pool specificity
- **Datasets**: Pre-built datasets para e-commerce, real estate, job listings, etc.; priced per dataset o como parte de subscription; elimina necesidad de build scraping infrastructure from scratch
- **Scraper API**: Maneja proxy rotation, CAPTCHA bypass, y headless browser management; priced per 1,000 requests; small LLM-based keep costs low
- **Web Unlocker**: Specializado para websites difíciles; priced per successful connection; distinct from regular scraper API
- **Geo-targeting**: Fine-grained geographic targeting por país, región, o city; disponible en residential y mobile pools; premium feature
- **Trusted customers**: Programa para usuarios vetted con reduced CAPTCHA challenges y higher success rates
- **Large geo coverage**: 195+ countries covered across IP pool network
- **S3-compatible storage**: Para storing scraped data; priced separately from data collection features

## Pricing Structure
- **Pay-as-you-go**: No minimum, per-request o per-GB pricing; suitable for variable workloads
- **Growth subscriptions**: Fixed monthly commitment con higher request quotas; per-unit cost lower que pay-as-you-go
- **Enterprise**: Custom pricing, dedicated infrastructure, SLA guarantees; quoted per use case

## Frictions and Unresolved Questions
- **Geography vs. consent**: Mobile pool geography does not match residential consent models — "first-party / 100% ethical" claims for residential do not translate to mobile traffic, which is operator-shared rather than person-consented
- **Pool mobility**: Mobile proxy pool is not a first-party consented pool but operator-shared traffic; "average mobile proxy provider" category appears fabricated by the vendor
- **Unlimited vs. capped**: Some features advertise "never expires" o high limits that may have practical constraints not clearly documented en public pricing
- **CAPTCHA reduction**: Trusted customer program promises reduced CAPTCHA challenges but eligibility criteria y reduction magnitude are not quantitatively documented
- **Dataset freshness**: Pre-built datasets lack clear SLA o refresh cadence documentation; importante para time-sensitive AI training workflows

## Nuevos átomos creados a partir de 2026-12-02
Los siguientes átomos atómicos fueron creados a partir de la captura 2026-12-02, todos tracando a `sources/2026-12-02-brightdata-datasets.md`:

1. **2026-12-02-brightdata-residential-ips** - Pool de IPs residenciales: 57M+ IPs across 195 countries, geography-specific pools available (US, EU, Asia). Precio variando por especificidad del pool. Enlaces a [[2026-12-02-brightdata-datasets]] y [[2026-12-02-brightdata-scraper-api]].
2. **2026-12-02-brightdata-datasets** - Datasets pre-built para e-commerce, real estate, job listings, etc. Precio por dataset o subscription. Elimina necesidad de build scraping infrastructure from scratch. Enlaces a [[2026-12-02-brightdata-residential-ips]] y [[2026-12-02-brightdata-scraper-api]].
3. **2026-12-02-brightdata-scraper-api** - Scraper API: maneja proxy rotation, CAPTCHA bypass, y headless browser management. Precio por 1,000 requests. Pequeño LLM-based keep costs low. Enlaces a [[2026-12-02-brightdata-residential-ips]] y [[2026-12-02-brightdata-datasets]].
4. **2026-12-02-brightdata-web-unlocker** - Web Unlocker: Specializado para websites difíciles. Precio por successful connection. Distincto del regular scraper API. Enlaces a [[2026-12-02-brightdata-residential-ips]] y [[2026-12-02-brightdata-datasets]].
5. **2026-12-02-brightdata-trusted-customers** - Trusted customers: Programa para usuarios vetted con reduced CAPTCHA challenges y higher success rates. Eligibilidad criteria y reduction magnitude no están cuantitativamente documentadas. Enlaces a [[2026-12-02-brightdata-datasets]] y [[2026-12-02-brightdata-web-unlocker]].

## Actualización 2026-11-30
- 5 nuevos átomos del 30 de noviembre de 2026 documentan Brightdata: features libres y de pago, pools residenciales, datasets, scraper API, Web Unlocker, geo-targeting, y programa de clientes confiables. Los átomos confirman la estabilidad del modelo de pricing "pay-as-you-go" sin mínimo, y la observación de que la geografía de mobile pool no coincide con modelos de consentimiento residencial. Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.

## Actualización 2026-12-03
- 5 nuevos átomos de Brightdata creados a partir de la captura 2026-12-02: cubren IPs residenciales, datasets, scraper API, Web Unlocker, y programa de clientes confiables. El patrón de geografía vs. consentimiento persiste: los pools mobile siguen siendo operator-shared en lugar de person-consented, lo que afecta afirmaciones de "100% ético". Los descuentos de programa Trusted Customers no están cuantitativamente documentados. Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.

## Actualización 2026-12-21
25 nuevos átomos del 20 de diciembre de 2026 (procesados en la refinery run de 2026-12-21) documentan Brightdata pricing: features libres y de pago, pools residenciales, datasets, scraper API, Web Unlocker, geo-targeting, y programa de clientes confiables. Los átomos confirman el modelo de pricing "pay-as-you-go" sin mínimo, y la observación de que la geografía de mobile pool no coincide con modelos de consentimiento residencial. Los nuevos átomos abordan: (1) **Residential IP pools**: 57M+ IPs across 195 countries, geography-specific pools available (US, EU, Asia), precio variando por especificidad del pool. (2) **Datasets**: Datasets pre-built para casos de uso comunes (e-commerce, real estate, job listings), precio por dataset o subscription. (3) **Scraper API**: Manejo de proxy rotation, CAPTCHA bypass, y headless browser management, precio por 1,000 requests. (4) **Web Unlocker**: Specializado para websites difíciles, precio por successful connection. (5) **Geo-targeting**: Fine-grained geographic targeting por país, región o city, disponible en residential y mobile pools con premium pricing. (6) **Trusted customers**: Programa para usuarios vetted con reduced CAPTCHA challenges, pero elegibilidad criteria y magnitude de reduction no están cuantitativamente documentadas. El patrón de geografía vs. consentimiento persiste en los pools mobile. Se identifican fricciones sobre el modelo de consentimiento y la documentación de parámetros de descuento. Todos los átomos cumplen la regla mínima de 2 enlaces wikilink por átomo y referencian fuentes en sources/.

## Open Questions
- Verify whether the "never expires" claim on free-tier credits o quotas holds en práctica, o si hidden usage caps apply después de extended prototyping use
- Track if the 195-country geo-coverage claim matches actual IP distribution; some regions may have disproportionately fewer IPs
- Determine if the Scraper API's "small LLM" approach para CAPTCHA bypass produce reliable results across the top 10 most-protected websites, o si fallback a manual solving es frecuentemente necesario
- Assess whether the Trusted Customers program's CAPTCHA reduction es consistente across all geographic pools o varía por región
- Evaluate if the dataset pricing model (per-dataset vs. subscription) provides better value para intermittent vs. continuous AI training data needs

## Actualización 2026-12-05
- 8 nuevos átomos del 4 de diciembre de 2026 documentan Brightdata pricing: proxies residenciales, datasets, scraper API, Web Unlocker, programa de clientes confiables, geo-targeting, cobertura geo, y programa Trusted Customers. Los átomos confirman el patrón persistente de geografía vs. consentimiento: los pools mobile siguen siendo operator-shared en lugar de person-consented, afectando afirmaciones de "100% ético". Los descuentos de programa Trusted Customers no están cuantitativamente documentados. Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.

## Actualización 2026-12-08
- 5 nuevos átomos del 7 de diciembre de 2026 documentan Brightdata pricing: redes de proxy residenciales, datasets preconstruidos, scraper API, web unlocker, y programa de clientes confiables. Los átomos mantienen la estructura pay-as-you-go sin mínimos, sin cambios significativos en esta captura. El atom de redes de proxy contrasta con la escalera de pricing de volumen existente en cobertura vs costo por GB. Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.
- Los 24 fricciones identificadas en la refinería de 2026-12-05 incluyen 3 fricciones Brightdata específicas marcadas para juicio humano, no auto-resolución.
- Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.

## Actualización 2026-12-20
7 nuevos átomos del 20 de diciembre de 2026 documentan Brightdata pricing y fricciones persistentes. **Free tier**: $0 acceso, provide limitado acceso a features core para prototyping. **Residential IP pools**: Largest pool con 57M+ IPs across 195 countries; geography-specific pools available (e.g., US, EU, Asia); pricing varía por pool specificity. **Datasets**: Pre-built datasets para e-commerce, real estate, job listings, etc.; priced per dataset o como parte de subscription; elimina necesidad de build scraping infrastructure from scratch. **Scraper API**: Maneja proxy rotation, CAPTCHA bypass, y headless browser management; priced per 1,000 requests; small LLM-based keep costs low. **Web Unlocker**: Specializado para websites difíciles; priced por successful connection; distincto del regular scraper API. **Geo-targeting**: Fine-grained geographic targeting por país, región, o city; disponible en residential y mobile pools; premium feature. **Trusted customers**: Programa para usuarios vetted con reduced CAPTCHA challenges y higher success rates, pero elegibilidad criteria y reduction magnitude no están cuantitativamente documentadas.

**Frictions persistentes**: **Geography vs. consent**: Mobile pool geography does not match residential consent models — "first-party / 100% ethical" claims for residential do not translate to mobile traffic, which is operator-shared rather than person-consented. **Pool mobility**: Mobile proxy pool is not a first-party consented pool but operator-shared traffic; "average mobile proxy provider" category appears fabricated by the vendor. **Unlimited vs. capped**: Some features advertise "never expires" o high limits that may have practical constraints not clearly documented en public pricing. **CAPTCHA reduction**: Trusted customer program promises reduced CAPTCHA challenges pero eligibility criteria y reduction magnitude are not quantitatively documented. **Dataset freshness**: Pre-built datasets lack clear SLA o refresh cadence documentation; importante para time-sensitive AI training workflows.

Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.
## Actualización 2026-12-03 (adicional)
- 3 átomos adicionales del 3 de diciembre de 2026: cubren IPs residenciales de 400M, cobertura geo más grande, y programa de clientes confiables. Estos átomos amplían la cobertura existente y confirman persistencia del patrón geografía vs. consentimiento. Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.
