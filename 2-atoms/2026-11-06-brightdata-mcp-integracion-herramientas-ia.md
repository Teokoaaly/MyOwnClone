---
id: 2026-11-06-brightdata-mcp-integracion-herramientas-ia
type: atom
certainty: solid
sources: [sources/2026-11-06-brightdata-pricing.md]
links: ["[[2026-1026-brightdata-5000-creditos-gratis-al-mes-para-cuentas-nuevas]]", "[[2026-1026-brightdata-control-panel-filtrar-por-creditos-gratis-y-sophie-como-soporte]]"]
---

## Claim
Bright Data documenta en la página de pricing capturada el 2026-11-06 **cuatro caminos de integración MCP** para herramientas de IA: Claude Code (`claude mcp add --transport sse brightdata "https://mcp.brightdata.com/sse?token=YOUR_API_KEY"`), Cursor (mismo comando SSE), Codex CLI (`codex mcp add brightdata --env API_TOKEN=YOUR_API_KEY -- npx -y @brightdata/mcp`), y Bright Data CLI (`npx -p @brightdata/cli brightdata --version`). Cada comando conecta la herramienta al servidor MCP de Bright Data usando la misma clave API.

## Why It Matters
Esta estandarización alrededor del protocolo MCP reduce la fricción de integración para equipos que usan agentes AI: pueden elegir su herramienta de desarrollo preferida sin necesidad de implementar adaptadores personalizados. Para el modelo de costos del vault, la disponibilidad de MCP significa que los agentes pueden acceder directamente a los productos de Bright Data (Web Unlocker, SERP API, Scraper API) desde el flujo de trabajo de IA, lo que elimina la capa intermedia de scripts personalizados y reduce la latencia en pipelines de datos donde la IA necesita acceder a datos en tiempo real. La consecuencia operativa es que la curva de adopción de Bright Data dentro de equipos de IA se acorta significativamente cuando ya usan una de las cuatro herramientas compatibles.

## Nota de verificación
Comandos extraídos de `sources/2026-11-06-brightdata-pricing.md`, líneas 79-111. Los cuatro comandios documentados son: (1) `claude mcp add --transport sse brightdata "https://mcp.brightdata.com/sse?token=YOUR_API_KEY"` (línea 88), (2) comando idéntico para Cursor, (3) `codex mcp add brightdata --env API_TOKEN=YOUR_API_KEY -- npx -y @brightdata/mcp` (línea 106), y (4) `npx -p @brightdata/cli brightdata --version` (línea 110). Los créditos gratuitos de 5.000 por mes (`2026-1026-brightdata-5000-creditos-gratis-al-mes-para-cuentas-nuevas`) se aplican al usar estos MCP connectors, ya que acceden a los mismos productos API subsidiados por el free tier.