# Backblaze B2 Cloud Storage Pricing and Features

*Last updated: 2026-12-03*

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
7 nuevos átomos del 3 de diciembre de 2026 documentan Backblaze B2 storage pricing: estructura de costos por TB/mes, comparativa con AWS S3, y confirmación de que el pricing pay-as-you-go no tiene multiplicador por usuario. Los átomos documentan la tarifa base de $5.75/TB/mes, el egress a $0.01/GB para los primeros 10TB/mes, y el almacenamiento gratuito de 10GB. Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.

## Open Questions
- Verify whether the $5.75/TB/month base rate holds across all regions or if regional variations exist
- Track if the 10 GB free tier limit resets monthly or accumulates, and whether it applies to egress as well as storage
- Determine if the volume discount thresholds are publicly documented or require sales contact for enterprise rates
- Assess whether the "no per-user seat multiplier" claim remains true for team accounts and organizational billing
- Evaluate if the egress rate of $0.01/GB is consistent across all geographic regions or varies by destination
