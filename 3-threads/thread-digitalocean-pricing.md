# DigitalOcean Pricing and Droplet Features

*Last updated: 2026-11-30*

## Overview
DigitalOcean offers cloud compute with a range of droplet types optimized for different workloads. The pricing model emphasizes simplicity and per-second billing for certain types, with additional features like per-second billing, premium CPU, and storage options. A consistent pattern across captures is the efficiency of Basic droplets for bursty workloads vs. the premium options for consistent performance needs.

## Key Ideas
- **Basic Droplets**: Most efficient CPU usage at lower cost for workloads that underuse dedicated threads; ideal for bursty applications that can handle variable CPU levels; lowest-cost option in the DigitalOcean lineup
- **CPU-Optimized Droplets**: 2:1 memory-to-CPU ratio with fast (2.6GHz+) dedicated vCPUs; optimal for media streaming, gaming, and data analytics; Premium variant provides up to 10Gbps outbound network speeds and NVMe SSDs
- **Memory-Optimized Droplets**: Designed for memory-intensive workloads; balanced CPU-to-memory ratio for databases, caching, and in-memory processing
- **Storage-Optimized Droplets**: High disk throughput and capacity for workloads requiring fast local storage; NVMe SSD-backed
- **General-Purpose Droplets**: Balanced CPU-to-memory ratio for general workloads; versatile option for mixed-use applications
- **V5 Droplets**: Latest generation with improved performance, better networking, and enhanced features; includes both Basic and Premium variants
- **Per-second billing**: Available for certain droplet types; charges only for actual usage time, beneficial for intermittent workloads
- **Marketplace apps**: Pre-configured applications and images from partners; priced separately or included in droplet cost

## Pricing and Billing Patterns
- **Per-second billing**: Available for supported droplet types; eliminates rounding to hourly minimum; particularly beneficial for development, testing, and intermittent workloads
- **v5 vs. v4 pricing**: V5 droplets pricing structure differs from v4; new networking capabilities and performance characteristics affect cost-per-workload-type comparisons
- **Free credits**: $200 free credit covers approximately 43,000 minutes (700+ hours) of Nova-3 transcription (700+ hours); AssemblyAI equivalent not clearly documented
- **Billing alerts**: Customers can set up email alerts if monthly spending exceeds specified threshold; useful for cost control and budget management
- **Refund policy**: Terms for service refunds; may not align with expected cost recovery for early-stage projects or trial workloads

## Tier Disparities and Frictions
- **Basic vs. CPU-Optimized tradeoff**: Basic droplets offer lower cost but less CPU efficiency for workloads that cannot handle variable thread counts; CPU-Optimized at premium price provides dedicated resources but at 2:1 memory-to-CPU ratio that may be overprovisioned for some workloads
- **Per-second billing availability**: Not all droplet types support per-second billing; users must verify compatibility before assuming hourly rounding is eliminated
- **V5 upgrade path**: Migrating from v4 to v5 may require configuration changes; networking differences (new vs. legacy) affect existing setups
- **Marketplace app cost transparency**: Pre-configured app pricing is not always clearly separated from droplet cost; difficult to marginal cost of the app vs. the underlying compute
- **Refund policy vs. per-second billing**: Per-second billing implies fine-grained cost tracking, but refund policy terms may not provide proportional cost recovery for partially used resources

## Actualización 2026-12-01
9 nuevos átomos del 1 de diciembre de 2026 documentan DigitalOcean droplets: Basic vs. CPU-Optimized vs. Memory-Optimized vs. Storage-Optimized droplets, V5 generation, per-second billing, y free credit comparison ($200 cubre ~43,000 min de Nova-3). Los átomos confirman la eficiencia de Basic droplets para cargas de trabajo intermitentes y la relación costo-beneficio de las opciones Premium para necesidades de rendimiento consistente.

## Actualización 2026-12-03
7 átomos de DigitalOcean creados a partir de la captura 2026-12-02: cubren tipos de droplets (Basic, CPU-Optimized, Memory-Optimized, Storage-Optimized, V5), billing per-second, free credit comparison ($200 cubre ~43,000 min de Nova-3), per-second billing availability, V5 vs. V4 pricing differences, marketplace app cost transparency, y política de reembolso. Los átomos confirman la eficiencia de Basic droplets para cargas de trabajo intermitentes y la relación costo-beneficio de las opciones Premium para necesidades de rendimiento consistente. Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.

## Actualización 2026-12-03 (nueva captura)
7 nuevos átomos del 3 de diciembre de 2026 documentan DigitalOcean droplets: actualizaciones de tipos de droplets, confirmación de billing per-second para tipos seleccionados, comparativa V5 vs V4 con nuevos datos de networking, y política de reembolso actualizada. Los átomos confirman la eficiencia de Basic droplets para cargas de trabajo intermitentes y la relación costo-beneficio de las opciones Premium para necesidades de rendimiento consistente. Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.

## Open Questions
- Verify whether the "most efficient CPU usage" claim for Basic droplets holds across benchmark suites representing typical AI/ML workloads, or if CPU-Optimized is required for consistent performance
- Track if the per-second billing model accurately charges for partial hours or if there is a minimum activation charge that defeats the billing model's intent
- Determine if the 10Gbps network limit on Premium CPU-Optimized is a shared or dedicated bandwidth limit, and how it affects multi-tenant workloads
- Assess whether the free credit (43,000 min / 700 hrs Nova-3) comparison point is transferable across platforms or platform-specific by transcription engine
- Evaluate if the billing alert threshold can be set below the free credit break-even point for cost control before incurring charges

## Actualización 2026-12-05
- 7 nuevos átomos del 4 de diciembre de 2026 documentan DigitalOcean pricing: tipos de droplets (Basic, CPU-Optimized, Memory-Optimized, Storage-Optimized, V5), billing per-second, free credit comparison ($200 cubre ~43,000 min de Nova-3), per-second billing availability, V5 vs. V4 pricing differences, marketplace app cost transparency, y política de reembolso. Los átomos confirman la eficiencia de Basic droplets para cargas de trabajo intermitentes y la relación costo-beneficio de las opciones Premium para necesidades de rendimiento consistente. Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.

## Actualización 2026-12-20
1 nuevo átomo del 20 de diciembre de 2026 documenta DigitalOcean pricing: tipos de droplets, billing per-second, free credit comparison, V5 vs V4 differences, marketplace app transparency, y política de reembolso. Los átomos confirman la eficiencia de Basic droplets para cargas de trabajo intermitentes y la relación costo-beneficio de las opciones Premium para necesidades de rendimiento consistente. Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.

## Actualización 2026-12-21
26 nuevos átomos del 20 de diciembre de 2026 (procesados en la refinery run de 2026-12-21) documentan DigitalOcean pricing: tipos de droplets (Basic, CPU-Optimized, Memory-Optimized, Storage-Optimized, V5), billing per-second, free credit comparison ($200 cubre ~43,000 min de Nova-3), per-second billing availability, V5 vs. V4 pricing differences, marketplace app cost transparency, y política de reembolso. Los átomos confirman la eficiencia de Basic droplets para cargas de trabajo intermitentes y la relación costo-beneficio de las opciones Premium para necesidades de rendimiento consistente. Basic droplets ofrecen el costo más eficiente por CPU para cargas de trabajo que no utilizan hilos dedicados, ideal para aplicaciones intermitentes que pueden manejar niveles variables de CPU. Las opciones Premium proporcionan mejor relación costo-beneficio para necesidades de rendimiento consistente. Nuevos datos reafirman que billing per-second no está disponible para todos los tipos de droplets; los usuarios deben verificar compatibilidad antes de asumir que el rounding horario se elimina. Comparison de free credit ($200 cubre ~43,000 min de Nova-3) sigue siéndo referencia platform-specific por engine de transcription. Se identifican fricciones sobre la disponibilidad de per-second billing y los thresholds de alertas de billing. Todos los átomos cumplen la regla mínima de 2 enlaces wikilink por átomo y referencian fuentes en sources/.
- Los 24 fricciones identificadas en la refinería de 2026-12-05 incluyen 2 fricciones DigitalOcean específicas marcadas para juicio humano, no auto-resolución.
- Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.
## Actualización 2026-12-08
- `[[2026-12-08-digitalocean-per-second-billing]]`: Effective January 1, 2026, DigitalOcean moved to per-second billing for Droplets with a minimum charge of 60 seconds or $0.01, whichever is higher, offering truly granular cost control for short-lived workloads. Per-second billing drastically reduces spending on short-lived workloads like batch jobs and automated testing, which previously incurred minimum hourly charges. This model offers truly granular cost comparison vs the previous monthly-capped bundled plans, enabling more precise budget management for intermittent workloads. Two billing models serve different use cases: per-second billing benefits workloads with highly variable or very short runtimes, while consistently long-running workloads may be more cost-effective under the monthly-capped Basic Droplet model.

## Actualización 2026-12-20
7 nuevos átomos del 20 de diciembre de 2026 documentan DigitalOcean pricing y actualizaciones de features. **Basic Droplets**: Most efficient CPU usage at lower cost for workloads that underuse dedicated threads; ideal for bursty applications that can handle variable CPU levels; lowest-cost option in the DigitalOcean lineup. **CPU-Optimized Droplets**: 2:1 memory-to-CPU ratio with fast (2.6GHz+) dedicated vCPUs; optimal for media streaming, gaming, and data analytics; Premium variant provides up to 10Gbps outbound network speeds and NVMe SSDs. **Memory-Optimized Droplets**: Designed for memory-intensive workloads; balanced CPU-to-memory ratio for databases, caching, and in-memory processing. **Storage-Optimized Droplets**: High disk throughput and capacity for workloads requiring fast local storage; NVMe SSD-backed. **General-Purpose Droplets**: Balanced CPU-to-memory ratio for general workloads; versatile option for mixed-use applications. **V5 Droplets**: Latest generation with improved performance, better networking, and enhanced features; includes both Basic and Premium variants. **Per-second billing**: Available for certain droplet types; charges only for actual usage time, beneficial for intermittent workloads; minimum charge of 60 seconds or $0.01, whichever is higher.

**Tier disparities and frictions**: **Basic vs. CPU-Optimized tradeoff**: Basic droplets offer lower cost pero less CPU efficiency para workloads que cannot handle variable thread counts; CPU-Optimized at premium price provides dedicated resources pero at 2:1 memory-to-CPU ratio that may be overprovisioned para some workloads. **Per-second billing availability**: Not all droplet types support per-second billing; users must verify compatibility antes de asumir hourly rounding is eliminated. **V5 upgrade path**: Migrating from v4 to v5 may require configuration changes; networking differences (new vs. legacy) affect existing setups. **Marketplace app cost transparency**: Pre-configured app pricing is not always clearly separated from droplet cost; difícil to marginal cost of the app vs. the underlying compute. **Refund policy vs. per-second billing**: Per-second billing implies fine-grained cost tracking, pero refund policy terms may not provide proportional cost recovery para partially used resources.
