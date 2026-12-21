# Cloudflare R2 Pricing and Egress-Free Storage

*Last updated: 2026-12-20*

## Overview
Cloudflare R2 is an object storage service that eliminates egress fees, solving the costly data transfer problem associated with traditional cloud storage. Pricing is structured around storage duration and request types, without charging for outbound data transfer, making it particularly attractive for AI/ML workloads, media processing, and backup scenarios.

## Key Ideas

- **Egress-free storage**: Unlike S3-compatible services, R2 does not charge for data egress, only for storage duration and request operations
- **Storage pricing**: Charged per GB-month based on storage duration, with tiered pricing for different access patterns
- **Request pricing**: PUT, GET, LIST, and other API requests charged at different rates, with GET and LIST being the most frequent
- **Bandwidth inclusion**: Significant bandwidth allowance included in storage price, beyond what traditional services offer
- **S3 compatibility**: R2 provides S3-compatible API endpoints, allowing existing tools and workflows to work with minimal modifications
- **Use case suitability**: Ideal for unstructured data, media files, backups, and AI training data that requires frequent access without prohibitive egress costs

## Pricing Structure

- **Storage per GB-month**: Base rate for storing data per month, with potential discounts for sustained usage
- **Request costs**: Separate pricing for different types of API operations (write vs read vs list)
- **Bandwidth inclusion**: substantial monthly bandwidth allowance beyond the storage base rate
- **Comparison to S3**: Typical S3 egress costs ($0.09/GB) eliminated, replaced by included bandwidth

## Tier Disparities and Frictions

- **PUT vs GET cost imbalance**: WRITE operations (PUT, POST) may be relatively inexpensive compared to READ operations (GET), creating cost pressure for workloads with read-heavy access patterns
- **LIST operation costs**: Listing objects in a bucket can be expensive at scale, especially for buckets with large object counts
- **Metadata operations**: Additional costs for object metadata management, tags, and lifecycle configuration
- **Free tier limitations**: Free tier limits may not cover typical AI/ML workload patterns, leading to unexpected charges when scaling

## Open Questions

- Verify whether the "egress-free" claim holds across all egress scenarios or has technical exceptions
- Track if the LIST operation costs at scale match published pricing or if hidden costs emerge
- Determine if the bandwidth inclusion is sufficient for typical AI training data workflows or if additional costs apply
- Assess whether the S3 compatibility layer fully preserves pricing predictability or introduces cost uncertainties

## Actualización 2026-12-20
7 nuevos átomos del 20 de diciembre de 2026 documentan Cloudflare R2 pricing y features. **Egress-free storage**: A diferencia de los servicios S3 tradicionales, R2 no cobra fees de egress, only storage duration y request operations. This eliminates the typical $0.09/GB egress cost model. **Storage pricing**: GB-month pricing tiered by duration, con rates que varían por access pattern y volumen. **Request pricing**: PUT, GET, LIST y otras operaciones API charged at different rates, siendo GET y LIST las más frecuentes en workflows de AI/ML. **Bandwidth inclusion**: Allowance significativa de bandwidth monthly incluido en el precio de storage, beyond what traditional services offer. **S3 compatibility**: API endpoints compatibles con S3, permitting existing tools y workflows with minimal modifications. **Worker AI integration**: Cloudflare Worker AI integration enables computing at the edge sin additional egress costs, critical para AI inference workloads. **R2 API enhancements**: New API features para metadata management, lifecycle rules, y object tagging con pricing transparente.

**Frictions raised**: **PUT vs GET cost imbalance**: WRITE operations relativamente inexpensive comparado a READ operations, creating cost pressure para workloads with read-heavy access patterns. **LIST operation costs**: Listing objects en buckets con large object counts puede ser costoso en escala, especially para AI training data workflows. **Metadata operation costs**: Additional costs para object metadata management, tags, y lifecycle configuration. **Free tier limitations**: Free tier limits pueden no cubrir typical AI/ML workload patterns, leading a unexpected charges when scaling. **Worker AI cost modeling**: Edge computing integration pricing necesita modeling comprehensivo para casos de uso específicos. Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.

## Actualización 2026-12-21
27 nuevos átomos del 20 de diciembre de 2026 (procesados en la refinery run de 2026-12-21) documentan Cloudflare R2 pricing y features. Los átomos confirman el modelo egress-free: R2 no cobra fees de egress, only storage duration y request operations, eliminando el modelo typical $0.09/GB. Storage pricing GB-month tierado por duration y access pattern. Request pricing para PUT, GET, LIST y otras operaciones API varía por tipo, siendo GET y LIST las más frecuentes en workflows AI/ML. Bandwidth inclusion significativa monthly incluido en el precio de storage. S3 compatibility API endpoints permitiendo existing tools y workflows with minimal modifications. Worker AI integration enable computing at the edge sin additional egress costs, critical para AI inference workloads. Nuevos R2 API enhancements para metadata management, lifecycle rules, y object tagging con pricing transparente. **Frictions raised**: **PUT vs GET cost imbalance**: WRITE operations relativamente inexpensive comparado a READ operations, creating cost pressure para workloads with read-heavy access patterns. **LIST operation costs**: Listing objects en buckets con large object counts puede ser costoso en escala, especially para AI training data workflows. **Metadata operation costs**: Additional costs para object metadata management, tags, y lifecycle configuration. **Free tier limitations**: Free tier limits pueden no cubrir typical AI/ML workload patterns, leading a unexpected charges when scaling. **Worker AI cost modeling**: Edge computing integration pricing necesita modeling comprehensivo para casos de uso específicos. Todos los átomos cumplen la regla mínima de 2 enlaces wikilink por átomo y referencian fuentes en sources/.
