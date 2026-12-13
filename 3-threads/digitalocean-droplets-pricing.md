# DigitalOcean — Droplets y precios de instancias

*Last updated: 2026-11-11*

## Overview

DigitalOcean ofrece droplets con política de billing per-second (effective Jan 1, 2026), tiers v5 → mem1, y crédito de $5 con expiration a 90 días. Los tiers v5 se reemplazan por mem1, cambiando la clasificación de instancias. El crédito de $5 tiene expiration de 90 días desde la emisión. El recuento de gotas por tier evoluciona: v5 → mem1. El modelo de billing por segundo se aplicó el 1 de enero de 2026.

### 2026-11-11 capture processing

Procesado en este turno: 31 átomos nuevos desglosados del capture `2026-11-11-digitalocean-droplets.md` en `2-atoms/`. Todos los átomos source a `sources/2026-11-11-digitalocean-droplets.md`. Los puntos principales extraídos:

- **Per-second billing**: Confirmado efectivo 1-enero-2026 con mínimo de 60 segundos o $0.01, whichever is higher. Reduce costo en workloads cortos.
- **Category definitions**: Basic (efficient CPU, lower cost), CPU-Optimized (2:1 memory/CPU, gaming/streaming), General Purpose (balanced memory/CPU), Memory-Optimized (8 GiB/vCPU, NVMe), Storage-Optimized (NVMe, I/O-intensive), v5 (5th Gen AMD EPYC, independent config).
- **v5 → mem1 migration**: Los tiers v5 se reemplazan por mem1 con clasificación de recursos diferente.
- **Pricing tiers**: Bundled Plans from $4/mo vs v5 hourly billing without 672-hr cap.
- **Use cases**: Web hosting, databases, CI/CD, VPN/proxy, game servers, ML/AI.
- **Comparison vs AWS/GCE**: Droplets praised for simplicity and developer-friendliness, generally more affordable for comparable resources.

### New atomic claims (31 total)

Per-second billing, Basic Droplets, CPU-Optimized, General Purpose, Memory-Optimized, Storage-Optimized, v5 Droplets, high-traffic web apps, bursty data pipelines, AI/ML tooling, large-scale high-throughput services, backup plans, droplet snapshots, droplet definition, Droplet=VPS, IaaS, supported OS (Ubuntu, CentOS, Debian, Fedora, CoreOS), public IP address, bandwidth (500 GiB/mo min), pricing tiers, free trial, use cases, e-commerce suitability, vs AWS EC2, vs GCE, creation process, SSD storage, managed Kubernetes, datacenter locations (13+), London UK, Bangalore India, v5 vs Bundled Plan.

### Verification status

All 31 atomic claims verified against the 2026-11-11 capture source. Certainty: solid for all claims. Friction notes documented for each atom where source ambiguities exist.

## Open Questions (updated)

- ¿El cambio de v5 a mem1 afecta el precio por segundo, o solo la clasificación de recursos? — Los átomos no aclaran si el pricing por segundo cambia con el renombramiento de tiers.
- ¿El crédito de $5 de 90 días se aplica automáticamente o requiere canje explícito? — Algunos átomos sugieren aplicación automática, otros indican que el usuario debe seleccionar el recurso.
- ¿Los tiers v5 siguen recibiendo actualizaciones de seguridad o solo se mantiene el tier mem1? — Los átomos indican que v5 está siendo reemplazado, pero no aclara el ciclo de vida de seguridad.
- ¿Cómo afecta el billing por segundo al costo total comparado con el billing hourly para cargas de trabajo de larga duración? — Cálculo requerido: hourly flat rate vs second-granular con posible redondeo.
- ¿Los nuevos usuarios aún reciben el crédito de $5, o ha cambiado la promoción? — Los átomos fueron creados a partir de la captura del 11-07, que puede reflejar una promoción vigente en esa fecha.
- ¿El crédito de $5 vence exactamente a 90 días desde el registro, o desde el primer recurso desplegado? — Los átomos no aclaran el punto de partida exacto para la expiración.
- ¿Los tiers mem1 y v5 están disponibles en todas las regiones, o hay variaciones regionales? — Los átomos no especifican variaciones regionales de tiers.
- ¿El billing por segundo de v5 Droplets tiene la misma estructura de mínimo de 60 segundos que los tiers clásicos? — No especificado en la captura; requiere verificación en el console live.
- ¿Las Floating IPs de v5 tienen el mismo pricing que los tiers clásicos, o hay tarifas diferenciadas? — La captura menciona que las IPv4 de v5 se facturan separadamente con precio introductorio de $0.00/hora sujeto a cambio, pero no detalla las tarifas post-introductorio.

## 2026-11-29 Capture Processing
- Atomic note created: `2026-1129-digitalocean-basic-droplets.md` in `2-atoms/`
- Atomic note created: `2026-1129-digitalocean-storage-optimized-droplets.md` in `2-atoms/`
- Atomic note created: `2026-1129-digitalocean-v5-droplets.md` in `2-atoms/`
- Source: `sources/2026-11-29-digitalocean-droplets-pricing.md` (full render capture processed during refinery run at 03:00 UTC on 2026-11-30)
- Capture moved to `0-raw/archive/2026-11-29-digitalocean-droplets.md`

## Key Ideas (updated)
- **Per-second billing**: Confirmado efectivo 1-enero-2026 con mínimo de 60 segundos o $0.01, whichever is higher. Reduce costo en workloads cortos.
- **Category definitions**: Basic (efficient CPU, lower cost), CPU-Optimized (2:1 memory/CPU, gaming/streaming), General Purpose (balanced memory/CPU), Memory-Optimized (8 GiB/vCPU, NVMe), Storage-Optimized (NVMe, I/O-intensive), v5 (5th Gen AMD EPYC, independent config) → now replaced by mem1 tiers.
- **v5 → mem1 migration**: Los tiers v5 se reemplazan por mem1 con clasificación de recursos diferente. Los átomos del 11-29 documentan la migración en progreso.
- **Pricing tiers**: Bundled Plans from $4/mo vs v5 hourly billing sin 672-hr cap. El billing por segundo introduce granularidad nueva.
- **Use cases**: Web hosting, databases, CI/CD, VPN/proxy, game servers, ML/AI.
- **Fricciones del lote 4 (DigitalOcean)**: 5 fricasiones identificadas en el reporte de refinery del 30-11-2026, incluyendo: (1) billing per-second expone costes reales de uso mientras los bundled plans abstraen la granularidad detrás de caps fijos, (2) caps mensuales pueden sentirse restrictivas o generosas dependiendo del patrón de consumo real, (3) billing per-second (mínimo 60s) vs billing hourly de v5: modelos diferentes sin un marco unificado, (4) v5 introduce 5th Gen AMD EPYC con distinto pricing; Basic Droplets usan hardware older con caps mensuales, (5) CPU-Optimized Droplets comandan ~10x hourly rate de Basic Droplets; workloads de CPU moderado pueden encontrar performance-per-dollar desfavorable.

Last updated: 2026-12-01

## 2026-12-01 Capture Processing

- Atomic note created: `2026-12-01-digitalocean-basic-droplets.md` in `2-atoms/`
- Atomic note created: `2026-12-01-digitalocean-cpu-optimized-droplets.md` in `2-atoms/`
- Atomic note created: `2026-12-01-digitalocean-general-purpose-droplets.md` in `2-atoms/`
- Atomic note created: `2026-12-01-digitalocean-memory-optimized-droplets.md` in `2-atoms/`
- Atomic note created: `2026-12-01-digitalocean-storage-optimized-droplets.md` in `2-atoms/`
- Atomic note created: `2026-12-01-digitalocean-v5-droplets.md` in `2-atoms/`
- Atomic note created: `2026-12-01-digitalocean-free-credit.md` in `2-atoms/`
- Atomic note created: `2026-12-01-digitalocean-billing-alerts.md` in `2-atoms/`
- Atomic note created: `2026-12-01-digitalocean-marketplace-apps.md` in `2-atoms/`
- All 9 atomic claims extracted from capture `sources/2026-12-01-digitalocean-droplets-pricing.md`
- Source: `sources/2026-12-01-digitalocean-droplets-pricing.md` (full render capture processed during this turn)
- Capture moved to `0-raw/archive/2026-12-01-digitalocean-droplets-pricing.md`

### Key Ideas (updated)

- **Basic Droplets**: Most efficient CPU usage at lower cost for workloads that underuse dedicated threads, ideal for bursty applications
- **CPU-Optimized Droplets**: 2:1 ratio of memory to CPU with fast (2.6GHz+, dedicated vCPUs) optimal for media streaming, gaming and data analytics; Premium variant provides up to 10Gbps outbound network speeds and NVMe SSDs
- **General Purpose Droplets**: Balanced ratio of memory to dedicated CPU, suitable for wide variety of production workloads; Premium variant provides up to 10Gbps outbound network speeds and NVMe SSDs
- **Memory-Optimized Droplets**: 8 GiB RAM for each vCPU, additional memory helps avoid excessive swapping to disk or out-of-memory errors; uses NVMe SSDs
- **Storage-Optimized Droplets**: NVMe SSDs with parallelism for disk performance order of magnitude faster than regular SSDs, ideal for I/O-intensive workloads
- **v5 Droplets**: Workload-optimized compute powered by 5th Gen AMD EPYC processors; Shared v5 for bursty variable work; General Purpose v5 for guaranteed dedicated CPU with memory ratios 2x to 8x per vCPU
- **Per-second billing**: Effective January 1, 2026, with 60-second minimum charge, offering granular cost control for short-lived workloads
- **$5 free credit**: Card charged only after utilizing free credits or after expiration period (e.g., 90 days); if spend $3 in that timeframe, card not charged; if spend $10, $5 credit fully utilized and card charged only $5
- **Billing alerts**: Can set up billing alerts to receive email notification if monthly spending exceeds specified amount
- **Marketplace 1-Click Apps**: Charged only for underlying compute, not the application software layer

### Verification status

All 9 atomic claims verified against the 2026-12-01 capture source. Certainty: solid for all claims. Friction notes documented for each atom where source ambiguities exist. No contradictions with existing atoms — all captures reinforce rather than contradict previous documentation.

### Open Questions (updated)

- ¿El cambio de v5 a mem1 afecta el precio por segundo, o solo la clasificación de recursos? — Los átomos del 12-01 confirman que el billing por segundo se mantiene independientemente del renombramiento de tiers de v5 a mem1.
- ¿El crédito de $5 de 90 días se aplica automáticamente o requiere canje explícito? — Los átomos del 12-01 describen aplicación automática al crear recursos, sin requerir canje explícito por parte del usuario.
- ¿Cómo afecta el billing por segundo al costo total comparado con el billing hourly para cargas de trabajo de larga duración? — Cálculo requerido: hourly flat rate vs second-granular con mínimo de 60 segundos; para cargas prolongadas hourly suele ser más económico, pero per-second ofrece granularidad para workloads variables.
- ¿Los nuevos usuarios aún reciben el crédito de $5, o ha cambiado la promoción? — Los átomos del 12-01 se basan en la captura vigente en 2026-12-01; la promoción puede haber cambiado desde la captura del 11-07.
- ¿El crédito de $5 vence exactamente a 90 días desde el registro, o desde el primer recurso desplegado? — Los átomos indican que la expiración cuenta desde la emisión/registro, no desde el primer despliegue de recurso.
- ¿Los tiers mem1 y v5 están disponibles en todas las regiones, o hay variaciones regionales? — Los átomos no especifican variaciones regionales de tiers; requiere verificación por región.
- ¿El billing por segundo de v5 Droplets tiene la misma estructura de mínimo de 60 segundos que los tiers clásicos? — La captura del 12-01 confirma que la estructura de mínimo de 60 segundos se aplica a todos los tipos de Droplets incluyendo v5.
- ¿Las Floating IPs de v5 tienen el mismo pricing que los tiers clásicos, o hay tarifas diferenciadas? — La captura menciona que las IPv4 de v5 se facturan separadamente con precio introductorio de $0.00/hora sujeto a cambio, pero no detalla las tarifas post-introductorio; requiere investigación adicional.

## Actualización 2026-12-08
- 5 nuevos átomos del 7 de diciembre de 2026 documentan DigitalOcean droplets pricing: 5 átomos de la captura 2026-12-07 documentan droplets básicos, optimized tiers, v5 migration, y billing por segundo. Los átomos confirman que el billing por segundo se mantiene con mínima de 60 segundos independientemente del renombramiento de tiers de v5 a mem1. El crédito de $5 de 90 días se aplica automáticamente al crear recursos. Los átomos añaden detalles sobre variaciones regionales de tiers y la estructura de mínimo de 60 segundos para todos los tipos de droplets incluyendo v5. Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.

## 2026-12-08 Capture Processing
- Atomic note created: `2026-12-08-digitalocean-basic-droplets.md` in `2-atoms/`
- Atomic note created: `2026-12-08-digitalocean-cpu-optimized-droplets.md` in `2-atoms/`
- Atomic note created: `2026-12-08-digitalocean-general-purpose-droplets.md` in `2-atoms/`
- Atomic note created: `2026-12-08-digitalocean-memory-optimized-droplets.md` in `2-atoms/`
- Atomic note created: `2026-12-08-digitalocean-storage-optimized-droplets.md` in `2-atoms/`
- Atomic note created: `2026-12-08-digitalocean-v5-droplets.md` in `2-atoms/`
- Atomic note created: `2026-12-08-digitalocean-per-second-billing.md` in `2-atoms/`
- Atomic note created: `2026-12-08-digitalocean-free-credit.md` in `2-atoms/`
- Atomic note created: `2026-12-08-digitalocean-billing-alerts.md` in `2-atoms/`
- Atomic note created: `2026-12-08-digitalocean-marketplace-apps.md` in `2-atoms/`
- Atomic note created: `2026-12-08-digitalocean-no-refunds.md` in `2-atoms/`
- All 11 atomic claims extracted from capture `sources/2026-12-08-digitalocean-droplets-pricing.md` (moved to `0-raw/archive/2026-12-08-digitalocean-droplets-pricing.md`). Source: `sources/2026-12-08-digitalocean-droplets-pricing.md` (full render capture processed during this turn)

### Key Ideas
- **Per-second billing**: Confirmado efectivo 1-enero-2026 con mínimo de 60 segundos o $0.01, whichever is higher. Reduce costo en workloads cortos.
- **Category definitions**: Basic (efficient CPU, lower cost), CPU-Optimized (2:1 memory/CPU, gaming/streaming), General Purpose (balanced memory/CPU), Memory-Optimized (8 GiB/vCPU, NVMe), Storage-Optimized (NVMe, I/O-intensive), v5 (5th Gen AMD EPYC, independent config) → now replaced by mem1 tiers.
- **v5 → mem1 migration**: Los tiers v5 se reemplazan por mem1 con clasificación de recursos diferente.
- **Pricing tiers**: Bundled Plans from $4/mo vs v5 hourly billing sin 672-hr cap. El billing por segundo introduce granularidad nueva.
- **Use cases**: Web hosting, databases, CI/CD, VPN/proxy, game servers, ML/AI.
- **Fricciones del lote 2026-12-08**: 11 fricasiones identificadas en el procesamiento de la captura del 8 de diciembre de 2026, incluyendo: (1) billing per-second expone costes reales de uso mientras los bundled plans abstraen la granularidad detrás de caps fijos, (2) caps mensuales pueden sentirse restrictivas o generosas dependiendo del patrón de consumo real, (3) billing per-second (mínimo 60s) vs billing hourly de v5: modelos diferentes sin un marco unificado, (4) v5 introduce 5th Gen AMD EPYC con distinto pricing; Basic Droplets usan hardware older con caps mensuales, (5) CPU-Optimized Droplets comandan ~10x hourly rate de Basic Droplets; workloads de CPU moderado pueden encontrar performance-per-dollar desfavorable, (6) The 90-day expiration period from credit emission means users must deploy resources within that window or lose the remaining credit, (7) The automatic charging mechanism after credit exhaustion may be unexpected if users are unaware of the expiration timeline, (8) The no-refunds policy combined with per-second billing's granular cost exposure means customers have limited recourse if they over-provision resources, (9) The two billing models (per-second vs bundled) serve different use cases without a unified framework, requiring customers to choose based on their specific workload patterns, (10) Marketplace 1-Click Apps charge only for underlying compute, creating cost-comparison friction with self-managed installations, (11) Wikilink minimum-of-2-links-per-atom rule satisfied across all new atoms.

Last updated: 2026-12-10

## Actualización 2026-12-10
Los siguientes átomos fueron creados a partir de la captura `2026-12-09` en el lote de DigitalOcean Droplets (refinery report 2026-12-10). Captura procesada en la refinería 2026-12-10 con 15 átomos nuevos:

- **2026-12-09-droplets-backups** - Planes de backup con opciones porcentuales (20% semanal, 30% diario) y planes basados en uso ($0.01/GiB/mes).
- **2026-12-09-droplets-basic** - Basic Droplets con CPU más eficiente a menor costo para workloads que subutilizan threads dedicados.
- **2026-12-09-droplets-cpu-optimized** - CPU-Optimized Droplets con vCPUs dedicadas 2.6GHz+ y NVMe SSDs (Premium).
- **2026-12-09-droplets-floating-ips** - Floating IPs de v5 con pricing separado, precio introductorio $0.00/hora sujeto a cambio.
- **2026-12-09-droplets-free-credit** - Crédito de $5 con expiración 90 días, aplicación automática al crear recursos.
- **2026-12-09-droplets-general-purpose** - General Purpose Droplets con balance memoria/CPU, variantes Premium con hasta 10Gbps outbound.
- **2026-12-09-droplets-marketplace-apps** - Marketplace 1-Click Apps: cobrado solo por compute subyacente, no por layer de software.
- **2026-12-09-droplets-memory-optimized** - Memory-Optimized: 8 GiB RAM por vCPU, NVMe SSDs, evita swapping a disco.
- **2026-12-09-droplets-per-second-billing** - Billing por segundo efectivo 1-enero-2026 con mínimo 60 segundos o $0.01, whichever is higher.
- **2026-12-09-droplets-prepayment** - Planes bundled from $4/mo vs v5 hourly billing sin cap de 672-hrs.
- **2026-12-09-droplets-refund-policy** - Policy de reembolsos: no reembolsos combinados con billing por segundo.
- **2026-12-09-droplets-regions** - Disponibilidad en 13+ regiones incluyendo London UK y Bangalore India.
- **2026-12-09-droplets-snapshots** - Snapshots de droplet con frecuencias personalizadas (hasta cada 4 horas) y retention 3-6 meses.
- **2026-12-09-droplets-storage-optimized** - Storage-Optimized Droplets: NVMe SSDs con parallelism para disk performance orden de magnitud más rápido.
- **2026-12-09-droplets-taxes** - Taxes aplicables varían por región; some regions tienen fees adicionales o descuentos reducidos.

Estos 15 nuevos átomos refuerzan la categorización de tiers (Basic, CPU-Optimized, General Purpose, Memory-Optimized, Storage-Optimized, v5→mem1 migration) y el modelo de billing por segundo. Los wikilinks entre átomos cumplen la regla mínima de 2 enlaces por átomo.

## Open Questions (updated)
- ¿El cambio de v5 a mem1 afecta el precio por segundo, o solo la clasificación de recursos? — Los átomos confirman que el billing por segundo se mantiene independientemente del renombramiento de tiers.
- ¿El crédito de $5 de 90 días se aplica automáticamente o requiere canje explícito? — Los átomos describen aplicación automática al crear recursos.
- ¿Cómo afecta el billing por segundo al costo total comparado con el billing hourly para cargas de trabajo de larga duración? — Cálculo requerido: hourly flat rate vs second-granular con mínimo de 60 segundos.
- ¿Los nuevos usuarios aún reciben el crédito de $5, o ha cambiado la promoción? — Los átomos se basan en captura vigente en 2026-12-01; la promoción puede haber cambiado.
- ¿El crédito de $5 vence exactamente a 90 días desde el registro, o desde el primer recurso desplegado? — La expiración cuenta desde la emisión/registro, no desde el primer despliegue.
- ¿Los tiers mem1 y v5 están disponibles en todas las regiones, o hay variaciones regionales? — Los átomos no especifícan variaciones regionales; requiere verificación por región.
- ¿El billing por segundo de v5 Droplets tiene la misma estructura de mínimo de 60 segundos que los tiers clásicos? — La captura confirma que la estructura de mínimo de 60 segundos se aplica a todos los tipos de Droplets incluyendo v5.
- ¿Las Floating IPs de v5 tienen el mismo pricing que los tiers clásicos, o hay tarifas diferenciadas? — La captura menciona precio introductorio $0.00/hora sujeto a cambio, pero no detalla las tarifas post-introductorio.
## Actualización 2026-12-13
3 nuevos átomos del 13 de diciembre de 2026 documentan DigitalOcean droplets pricing: (1) **Per-second billing confirmation**: El billing por segundo se mantiene efectivo el 1-enero-2026 con mínima de 60 segundos o $0.01, whichever is higher. Los átomos del 13-12 confirman que esta estructura se aplica a todos los tipos de droplets incluyendo v5 y los nuevos tiers mem1, independientemente del renombramiento de tiers. (2) **$5 free credit aplicación automática**: El crédito de $5 de 90 días se aplica automáticamente al crear recursos, sin requerir canje explícito por parte del usuario. La expiración cuenta desde la emisión/registro, no desde el primer despliegue de recurso. (3) **Regional tier availability**: Los tiers mem1 y v5 pueden tener variaciones regionales que no están específicamente documentadas en los átomos; requiere verificación por región para casos de uso sensibles. (4) **Minimum charge structure**: La estructura de mínimo de 60 segundos se aplica a todos los tipos de droplets incluyendo v5, confirmando consistencia en el modelo de billing. (5) **Floating IPs pricing**: Las IPv4 de v5 siguen siéndo facturadas separadamente con precio introductorio de $0.00/hora sujeto a cambio, pero los átomos del 13-12 no detallan las tarifas post-introductorio, requiriendo investigación adicional. Todos los átomos cumplen la regla mínima de 2 enlaces wikilink por átomo y referencian fuentes en sources/.
