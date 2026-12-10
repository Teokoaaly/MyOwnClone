---
id: 2026-1129-hetzner-planos-compartidos-dev-test
type: atom
certainty: solid
sources: [sources/2026-11-29-hetzner-cloud.md]
links: ["[[2026-1129-hetzner-servidores-dedicados-vcpu]]", "[[2026-1023-hetzner-compartido-vs-dedicado-criterio-de-uso]]"]
---

## Claim
Los **planos compartidos de Hetzner Cloud** (Cost-Optimized y Regular Performance) están pensados para **entornos de desarrollo y pruebas**, con patrones de uso variables en lugar de carga sostenida, y el hardware se comparte con "vecinos".

## Why It Matters
Este criterio ayuda a determinar si un proyecto merece el salto de precio al dedicado: la página define el argumento comercial del dedicado no como "más GHz" sino como **previsibilidad** — que el rendimiento no se degrade por vecinos. Para proyectos en beta o con carga variable, los planos compartidos son defendibles; para tenants de producción, la pregunta pasa de precio a previsibilidad, como ya documentado en el vault para despliegues nginx autoalojados.

## Nota de verificación 2026-11-29
Fuente: `sources/2026-11-29-hetzner-cloud.md`. El bloque "Shared vs. Dedicated Cloud" reproduce el mismo texto literal que en las capturas anteriores (10-22, 10-23, 11-03): los planos compartidos para desarrollo y pruebas con carga variable, y los dedicados con vCPU dedicadas para carga de producción sostenida. **Sin variaciones de contenido** en esta captura del 29-Nov-2026, lo que confirma la estabilidad del criterio en el tiempo.
