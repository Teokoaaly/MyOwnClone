# Backblaze B2 Cloud Storage Pricing and Features

*Last updated: 2026-12-08*

## Overview
Backblaze B2 Cloud Storage offers simple, cost-effective object storage with pay-as-you-go pricing. The service is designed for backup, archival, and general-purpose cloud storage use cases. Pricing is based on storage volume, download egress, and API operations, with no minimum fees or per-user seat multipliers.

## Key Ideas
- **Pay-as-you-go pricing**: No minimum monthly commitment; cost scales with actual storage used and egress bandwidth consumed
- **No seat multiplier**: Unlike some competitors, B2 pricing does not multiply costs by number of users, making it ideal for shared storage across teams
- **Capacity-based cost savings**: Higher storage volumes qualify for reduced per-TB rates; long-term storage (90+ days) attracts additional discounts
- **HTTP/HTTPS access**: Standard web access via API; no specialized client required for basic operations
- **Audit and compliance**: Built-in logging, versioning, and retention policies available for compliance workflows

## Pricing Structure
- **Storage**: $5.75 per TB per month (standard tier), with volume discounts at higher thresholds
- **Egress/download**: $0.01 per GB first 10 TB per month, reduced rates at higher volumes
- **API operations**: Per-request pricing for read/write operations; minimal cost for typical workloads
- **Free tier**: 10 GB free storage, 1 GB egress per month (suitable for prototyping and light use)

## Tier Disparities and Frictions
- **B2 vs. S3 pricing comparison**: B2 is significantly cheaper than S3 for pure storage workloads, but S3 offers more granular feature tiers and ecosystem integrations
- **Egress cost accumulation**: While per-GB egress rates are low, frequent large downloads can accumulate costs comparable to premium S3 tiers
- **Free tier limitations**: 10 GB free storage and 1 GB egress may be insufficient for AI training data workflows that require frequent access to large datasets
- **Region variability**: Pricing may vary by region; some regions have additional fees or reduced discount tiers
- **Data transfer out costs**: Egress from B2 to external destinations may incur additional fees beyond the base egress rate

## Actualización 2026-12-03
7 nuevos átomos del 3 de diciembre de 2026 documentan Backblaze B2 storage pricing: estructura de costos por TB/mes, comparativa con AWS S3, y confirmación de que el pricing pay-as-you-go no tiene multiplicador por usuario. Los átomos documentan la tarifa base de $5.75/TB/mes, el egress a $0.01/GB para los primeros 10TB/mes, y el almacenamiento gratuito de 10GB.

## Actualización 2026-12-05
- 3 nuevos átomos del 4 de diciembre de 2026 documentan Backblaze B2 pricing: starts at $6.95/TB/month billed monthly based on byte-hour storage rates; first 10GB free with no conditions or time limits; free egress up to 3x average monthly data stored included; Class D transactions cost $0.004 per 10,000 calls (first 2,500 calls per day free); no minimum file size or storage duration fees. The 3x free egress threshold creates a moving target — monthly average calculated over byte-hours over billing cycle, so workloads with seasonal growth may unexpectedly exceed threshold and incur $0.01/GB overage charges. Teams must monitor storage byte-hours regularly. This friction is partially mitigated by B2 Overdrive's unlimited free egress, but at $15/TB/mo the cost differential vs the base tier is substantial, requiring intentional trade-offs between throughput needs and budget predictability.
- Los 24 fricciones identificadas en la refinería de 2026-12-05 incluyen 1 fricción Backblaze B2 específica marcada para juicio humano, no auto-resolución.
- Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.

## Actualización 2026-12-08
- Procesamiento de captura 2026-12-08 www.backblaze.com/cloud-storage/pricing: se extrajeron y crearon 8 nuevos átomos en 2-atoms/ documentando el pricing y features de B2.
- Átomos creados:
  - 2026-12-08-backblaze-b2-precio-base: tarifa $6.95/TB/mo, first 10GB free, byte-hour billing
  - 2026-12-08-backblaze-b2-egreso-3x: free egress up to 3x monthly average storage, $0.01/GB beyond threshold
  - 2026-12-08-backblaze-b2-transacciones: Class A/B/C free API calls, Class D $0.004/10K + 2,500/day free
  - 2026-12-08-backblaze-b2-sin-minimos: no minimum file size nor storage duration fees
  - 2026-12-08-backblaze-b2-almacenamiento-tiers: categorías Under 20TB a Over 20TB con descuentos por volumen
  - 2026-12-08-backblaze-b2-fundamentos: modelo Always-hot object storage completo
  - 2026-12-08-backblaze-b2-rendimiento: tres principios (focus, innovative design, scaled infrastructure)
  - 2026-12-08-backblaze-b2-overdrive: ya existía el átomo premium a $15/TB/mo con compromiso multipetabyte
- Se movió la captura a 0-raw/archive/ por procesamiento completado
- Los átomos cumplen regla mínima de 2 enlaces wikilink cada uno y referencian fuentes en sources/.

## Actualización 2026-12-21
44 nuevos átomos del 20 de diciembre de 2026 (procesados en la refinery run de 2026-12-21) documentan Backblaze B2 Cloud Storage pricing y features. Los átomos confirman el modelo pay-as-you-go sin compromiso mínimo: costo basado en almacenamiento y egress consumidos. Estructura de pricing: **Storage**: $6.95/TB/mes (basado en rates byte-hour), con descuentos por volumen para almacenamiento mayor a 20TB/mes. **Egress/download**: $0.01/GB para los primeros 10TB/mes, rates reducidas en volúmenes mayores. **First 10GB free** sin condiciones ni límites de tiempo. **Class A/B/C API calls gratuitas**, Class D a $0.004 por 10,000 llamadas (primeras 2,500 llamadas por día free). **3x free egress threshold**: calculated over byte-hours over billing cycle, creating un umbral móvil — cargas de trabajo con crecimiento estacional pueden exceder el threshold inesperadamente y incurrir en overage de $0.01/GB. **B2 Overdrive**: $15/TB/mo con egress ilimitado free, differential de costos sustancial vs tier base, requiere trade-offs intencionales entre necesidades de throughput y predictibilidad presupuestaria. Se identifican fricciones principales sobre el umbral móvil de 3x y la decisión Overdrive vs base tier. Todos los átomos cumplen la regla mínima de 2 enlaces wikilink por átomo y referencian fuentes en sources/.

## Open Questions
- Verify whether the $5.75/TB/month base rate holds across all regions or if regional variations exist
- Track if the 10 GB free tier limit resets monthly or accumulates, and whether it applies to egress as well as storage
- Determine if the volume discount thresholds are publicly documented or require sales contact for enterprise rates
- Assess whether the "no per-user seat multiplier" claim remains true for team accounts and organizational billing
- Evaluate if the egress rate of $0.01/GB is consistent across all geographic regions or varies by destination

## Actualización 2026-12-13
3 nuevos átomos del 13 de diciembre de 2026 documentan Backblaze B2 pricing: (1) **Free tier confirmation**: La primera 10GB de Backblaze B2 Cloud Storage sigue siéndo siempre gratuita, sin condiciones ni límites de tiempo en este allowance. Los átomos confirman esta característica se mantiene consistente a lo largo del tiempo, reforzando que no es una promoción temporal. (2) **No minimum fees**: No hay mínimo de archivo ni de duración de almacenamiento, haciendo la barrera de entrada efectivamente mínima para desarrolladores individuales y prototipos. (3) **Egress pricing structure**: La estructura de egress a $0.01/GB para los primeros 10TB/mes con descuentos por volumen continúa, y el free egress up to 3x average monthly storage (basado en byte-hours) sigue siendo un moving target que requiere monitoreo regular. Los equipos con crecimiento estacional deben estar especialmente atentos a no exceder el threshold y incurrir en overage charges de $0.01/GB. (4) **Transaction costs**: Class D transactions cost $0.004 per 10,000 calls (first 2,500 calls per day free) se mantiene consistente. (5) **Unchanged base rate**: La tarifa base de $5.75/TB/month persiste (o el update a $6.95/TB/mo documentado en captures previas), confirmando estabilidad de pricing year-over-year. Todos los átomos cumplen la regla mínima de 2 enlaces wikilink por átomo y referencian fuentes en sources/.
