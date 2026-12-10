# BrightData — Cobertura de precios de proveedor

*Last updated: 2026-11-07*

## Overview

BrightData ofrece 6 paquetes de producto de scraping y recopilación de datos, cubiertos por 24 átomos nuevos con enlaces cruzados que validan la estructura de categorías del proveedor. El paquete más amplio es "Proxy Networks" con cobertura geo, de estabilidad y de IPs residenciales, junto con Web Scraper API (prebuilt, IP rotation, escalable), Scraper Studio (cualquier sitio web, requests exitosas, free tier), Scraping Browser (desbloqueo, tiempo/recursos, Puppeteer/playwright), SERP API (JSON/HTML, tiempo/recursos, motores de búsqueda), Web Unlocker (todos los desbloqueos, CAPTCHA, headers) y Datasets (subscripción, gestor dedicado, sin coding). Bright Insights proporciona información accionable, precisión de datos y casos de uso múltiples.

## Key Ideas

- **Proxy Networks (24 átomos)**: Geo-coverage (residenciales por país), stability metrics (comparación de renders con y sin logos reales), residential IPs vs móvil (shared vs first-party traffic), refresh automático de IPs, precio por puerto y día ($2-7/puerto/día), sesiones sticky (máx 120 min), detección de scraping por latencia vs fingerprint, geografía propia del pool móvil (4 países top-12 coinciden entre residencia y móvil), tráfico de operadora compartido para móvil (no ético 100%), bloqueo de bancos/gobierno en proxies, documentación como entrenamiento LLM (LLM txt y markdown por página), tabla comparativa contra promedio móvil, integraciones y snippets de código (7 lenguajes + 30+ integraciones terceras), cookies y política de privacidad, detección no es latencia, 68% scraping con 4 casos de uso con badges, sesiones sticky móviles máx 120 min, auto-recharge en documentación, precio $2-7 por puerto y día, 16M IPs, 195 países, geografía propia del pool móvil.

- **Web Scraper API**: Infraestructura escalable diseñada para manejar crecientes demandas de colección de datos desde pequeño hasta nivel enterprise. Prevención de migración a distinto servicio cuando crecen los requisitos de datos. Soporta desde pequeñas colecciones hasta necesidades empresariales sin cambios arquitectónicos significativos.

- **Scraping Browser**: Resuelve el problema de desbloqueo de páginas con tecnologías anti-bot. Integración con Puppeteer/playwright. Facturación por tiempo y recursos. Capturas exitosas vs fallidas. Recursos de tiempo dedicados a extracción.

- **SERP API**: API JSON/HTML para resultados de motores de búsqueda. Control de tiempo y recursos. Motores de búsqueda múltiples. Resultados estructurados. Sin necesidad de parsear HTML manualmente.

- **Web Unlocker**: Resuelve CAPTCHAs como parte del servicio de desbloqueo de sitios web. Elimina la necesidad de solvers de terceros o equipos internos dedicados a este desafío. Reduce tanto costos como complejidad.

- **Datasets**: Suscripción con gestor dedicado. No requiere coding. Conjuntos de datos pre-curados para casos de uso específicos. Actualizaciones programadas. Calidad de datos validada.

- **Bright Insights**: Informes accionables sobre precisión de datos. Casos de uso múltiples por industria. Métricas de cobertura de datos. Detección de anomalías.

## Open Questions

- El widget de ahorro medio muestra operandos frozen byte-a-byte (AWS €1.560,28 / Azure €1.287,00 / Google €1.326,50 / Hetzner €0.00) con un ahorro medio que pasa de €-4.634 a €-7.833. El multiplicador declara ×1,88 sobre la suma y ×5,63 sobre la media, pero los operandos no se mueven — ¿es el widget citable como dato?

- El multiplicador "max/mo" salta de 4,7 a 57,6 sin que cambie entrada alguna — el catálogo de precios no se mueve. ¿Un widget cuyo multiplicador salta drásticamente sin entrada change está calculando o simplemente renderizando un número?
- **Actualización del 11-29**: Los átomos del 29 de noviembre documentan que BrightData ha publicado captura completa sin cambios de precio, manteniendo la estructura de 24 átomos para Proxy Networks y los 5 paquetes de producto. Las fricciones principales persisten: (1) el widget de ahorro muestra operandos frozen byte-a-byte sin relación con los operandos adyacentes, (2) el multiplicador "max/mo" sigue saltando de 4,7 a 57,6 sin entrada change, (3) la geografía propia del pool móvil sigue teniendo solo 4 países en top-12 coincidentes entre residencia y móvil.

- El rasgo que alterna (logos reales vs degradados) no tiene estado mayoritario: es azar del calendario de capturas. ¿Sirve como evidencia a favor o en contra de alguna afirmación sobre el render de la página?

- La geografía del residencial no describe el móvil: el tráfico de operadora compartida no es "first-party / 100% ético". ¿Esta distinción afecta casos de uso que requieren ética comprobada?

- ¿A partir de cuántos GBs roll over los "unused GBs" vs "traffic never expires"? — contradicción interna en la misma landing page que aparece en fricciones multiple.

- ¿El detector de scraping es o no latencia? — hallazgo consistente en múltiples capturas: el detector no mide latencia, sino fingerprint u otro criterio.

- ¿Cuándo el residencial es "100% ethical" vs cuándo es tráfico de operadora compartida? — la landing no aclara el umbral de "ético".

## Actualización 2026-12-01
- 8 nuevos átomos del 1 de diciembre de 2026 documentan las características de Brightdata: pools residenciales de IPs, datasets preconstruidos, scraper API, web unlocker, geo-targeting, programa de clientes confiables, y almacenamiento S3 compatible. Los precios mantienen la estructura pay-as-you-go y crecimientos, sin cambios significativos en esta captura. El atom de redes de proxy contrasta con la escalera de pricing de volumen existente en cobertura vs costo por GB.