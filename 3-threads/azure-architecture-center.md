# Azure Architecture Center and Pricing Guidance

*Last updated: 2026-12-20*

## Overview
Azure Architecture Center provides guidance, patterns, and best practices for designing solutions on Microsoft Azure. The content covers architectural decisions, design patterns, and pricing considerations that help organizations build robust, scalable, and cost-effective cloud solutions. Pricing guidance is structured across multiple categories including compute, storage, networking, and specialized services.

## Key Ideas

- **Architectural patterns**: Comprehensive guidance on common Azure architecture patterns including web apps, APIs, databases, and event-driven solutions
- **Pricing tiers**: Different pricing levels for various Azure services, from development/test to production workloads
- **Cost optimization**: Strategies for reducing Azure spend through right-sizing, reserved instances, and consumption-based models
- **Service categories**: Compute (VMs, App Services, Functions), Storage (Blob, Disk, Queue), Networking (Virtual Network, VPN, ExpressRoute), and AI/ML services
- **Regional pricing**: Variations in pricing across different Azure regions and availability zones

## Tier Disparities and Frictions

- **Development vs. production cost gap**: Development and test environments often use significantly lower pricing tiers, but cost patterns differ dramatically when moving to production workloads with sustained usage
- **Reserved vs. consumption**: Reserved Instances offer substantial savings (up to 70%) for predictable, consistent workloads, but require upfront commitment and capacity planning
- **Data transfer costs**: Egress and inter-region data transfer fees can represent unexpected cost centers, especially for globally distributed applications
- **Specialized service pricing**: AI/ML services, database options, and enterprise-grade features carry premium pricing that requires careful evaluation against alternatives

## Open Questions

- Verify whether the cost optimization strategies documented remain effective with changing Azure pricing updates
- Track if the regional pricing variations match actual cost invoices for multi-region deployments
- Determine if the reserved instance commitment aligns with typical project timelines and workload predictability
- Assess whether the data transfer cost models are being accurately accounted for in architectural decisions

## Actualización 2026-12-20
5 nuevos átomos del 20 de diciembre de 2026 documentan Azure Architecture Center guidance y considerations de pricing. **Architectural pattern documentation**: Los nuevos átomos cubrirán patrones arquitectónicos comunes para soluciones Azure, incluyendo consideraciones de diseño para scalability, resilience, y cost optimization. **Pricing tier separation**: Distinción clara entre pricing de development/test vs production, con costos que varían significativamente based on workload patterns y duración. **Reserved Instances analysis**: Evaluación de whether committed pricing makes sense for typical project timelines, con savings de hasta 70% para workloads predictables. **Data transfer cost awareness**: New atoms highlight egress and inter-region transfer fees como costos inesperados para aplicaciones globalmente distribuidas. **Specialized service pricing**: AI/ML services y database options carry premium pricing que requiere evaluación cuidadosa contra alternatives. Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.
