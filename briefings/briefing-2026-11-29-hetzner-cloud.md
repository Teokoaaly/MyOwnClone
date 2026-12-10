# Morning Briefing — 2026-11-29

## What Came In

- **Sources processed:** 1 capture (`2026-11-29-hetzner-cloud.md`) processed. Raw capture of Hetzner Cloud pricing page, confirming stability of pricing structure versus prior captures from 10-22 through 11-03.
- **Atoms created:** 5 atomic notes in `2-atoms/`:
  - `2026-1129-hetzner-planos-compartidos-dev-test`: Planos compartidos para desarrollo y pruebas, con carga variable y hardware compartido.
  - `2026-1129-hetzner-servidores-dedicados-vcpu`: Servidores dedicados con vCPU dedicadas para carga de producción sostenida.
  - `2026-1129-hetzner-trafico-20tb-inclusivo`: 20 TB tráfico mensual incluido, €1.00 por TB adicional en EU, diferencia sustancial vs hyperscalers.
  - `2026-1129-hetzner-apps-un-clic`: Aplicaciones de un solo clic (Docker, WordPress, Nextcloud, Grafana, Jitsi Meet, Owncast, PhotoPrism, Prometheus, RustDesk, WireGuard).
  - `2026-1129-hetzner-sla-99-9-certificaciones`: SLA 99.9% uptime, soporte 24/7, certificaciones BSI C5, GDPR e ISO/IEC 27001, distintivo "Made in Germany".
- **Atoms extended:** 0 (all claims from this pricing page were already established in atoms from 10-22, 10-23, and 11-03 captures).
- **Captura movida:** `0-raw/2026-11-29-hetzner-cloud.md` → `0-raw/archive/2026-11-29-hetzner-cloud.md`

## Contradictions You Should Resolve

- No contradictions detected. Esta quinta captura consecutiva (después de 10-22, 10-23, 11-03) confirma que los bloques estáticos (precios "starting from", features, apps, zonas, cumplimiento, SLA) son idénticos a capturas previas, validando la estabilidad ofertada por Hetzner por cinco capturas consecutivas. Los únicos datos que varían entre capturas son los números del widget de comparación de tráfico hyperscaler, que son variables y no verificables en la fuente.

## Threads That Grew

- **[[3-threads/hetzner-cloud]]**: Updated to include the 5 new atoms `2026-1129-hetzner-*` en la sección "Nuevos átomos creados a partir de 2026-11-29". Verificación de estabilidad añadida al thread con nota de que el criterio compartido-vs-dedicado, los rangos de precios y las características de cumplimiento se mantienen invariantes desde 2026-10-22.

## One Thing Worth Your Attention Today

**Precios de catálogo invariantes tras cinco capturas consecutivas**: A diferencia de otros proveedores cuyo widget de precios dinámicos muestra números sin relación con los datos adyacentes, Hetzner mantiene sus precios "starting from" sin variaciones por quinto ciclo seguido (desde €5.99/mes para planos compartidos, €5.49 para Regular Performance, €36.99 para General Purpose dedicado). El vault puede confiar en estos datos de catálogo como firmes, a diferencia de los ahorros medios de tráfico widgetizados que fluctúan entre capturas sin que cambien los operandos subyacentes. **Acción:** Para decisiones de infraestructura que requieren datos citables, usar los precios de catálogo documentados en los átomos `2026-1129-hetzner-*` en lugar de los valores del widget de comparación en tiempo real.

## Total frictions in tracking: 0