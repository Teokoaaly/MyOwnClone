# Tailscale Documentation and Tailnet Expansion

*Last updated: 2026-12-05*

## Overview
Tailscale es una plataforma de conectividad Zero Trust que extiende el tailnet más allá de la red local mediante routers de subred, nodos de salida, integración con Docker, infraestructura de logging, integraciones de terceros y automaciones. Cada punto de expansión es un servicio configurable dentro del tailnet.

## Key Ideas
- **Tailnet expansion via subnet routers**: Extends the tailnet beyond the local network, allowing secure access to resources in other networks via configured subnet routers.
- **Exit nodes**: Allows routing tailnet traffic through a designated exit point, making it appear as if the client is in a different geographic location.
- **Docker integration**: Tailscale can be run as a Docker container, enabling easy deployment and management within containerized workflows.
- **Logging infrastructure**: Built-in logging captures connection events, authentication attempts, and network traffic for auditing and troubleshooting.
- **Third-party integrations**: Tailscale integrates with various third-party services and identity providers for enhanced management and authentication.
- **Automations**: Configurable automations for managing tailnet resources, such as automatic node registration and policy enforcement.
- **Zero Trust identity-based connectivity**: Tailscale replaces legacy VPN, SASE, and PAM with identity-driven access control, connecting remote teams, multi-cloud environments, CI/CD pipelines, Edge & IoT devices, and AI workloads.
- **Access management through user roles**: Organization settings (contact information, account plans, DNS name and domain) and granular resource permissions control who can access what within the tailnet.
- **Free vs. enterprise pathways**: Distinction between autoservicio (free "Get started") and enterprise (Contact Sales) pathways, as pricing and feature availability diverge between them.

## Tier Disparities and Frictions
- **Free vs. enterprise feature gap**: The free "Get started" pathway lacks the features and support available in the enterprise pathway, which requires contacting sales. This creates a situation where basic connectivity is free but advanced features require sales engagement.
- **Pricing transparency**: Tailscale KB contains no pricing data — any cost model must pull from out-of-KB sources, making it difficult to assess total cost of ownership without external research.
- **Identity provider dependency**: While basic tailnet operations don't require a separate identity provider, advanced features and enterprise pathways may depend on external identity management systems.
- **Resource permission granularity**: Granular resource permissions are available, but the vault must track the distinction between autoservicio and enterprise pathways for accurate access modeling.

## Open Questions
- Verify whether the free "Get started" pathway retains full functionality or if feature limitations apply after initial setup.
- Track if the zero-trust connectivity claim holds across all expansion points (subnet routers, exit nodes, Docker, Edge/IoT) or if some surfaces require additional trust assumptions.
- Determine if the lack of pricing data in Tailscale KB is intentional or if it creates a significant gap for cost modeling in the vault.
- Assess whether the enterprise pathway's feature set justifies the presumed cost for organizations with complex multi-cloud or IoT deployments.
- Evaluate whether the identity-based model adequately replaces traditional network-level trust for AI workloads with specific data residency requirements.

## Actualización 2026-12-05
- 3 nuevos átomos del 4 de diciembre de 2026 documentan Tailscale docs: tailnet expansion via subnet routers and exit nodes, Docker integration, logging infrastructure, third-party integrations, automaciones, y acceso management through user roles. Los átomos confirman que Tailscale replaces legacy VPN/SASE/PAM con conectividad identidad-driven. El patrón de free vs. enterprise pathways persiste, con pricing data ausente del KB y rastreable solo fuentes externas. Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.
- Los 24 fricciones identificados en la refinería de 2026-12-05 incluyen 0 fricciones Tailscale nuevas — los fricciones existentes sobre free vs. enterprise, pricing transparency, y identity provider dependency persisten.
- Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.

## Actualización 2026-12-08
- 1 nuevo átomo del 7 de diciembre de 2026 documenta Tailscale docs: actualización menor sobre automaciones y acceso management a través de roles de usuario. Los átomos confirman que Tailscale replaces legacy VPN/SASE/PAM con conectividad identidad-driven. El patrón de free vs. enterprise pathways persiste, con pricing data ausente del KB y rastreable solo fuentes externas. Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.

## Actualización 2026-12-13
6 nuevos átomos del 13 de diciembre de 2026 documentan Tailscale docs: (1) **Zero Trust identity-based connectivity**: Tailscale replaces legacy VPN, SASE, and PAM con conectividad identidad-driven, connecting remote teams, multi-cloud environments, CI/CD pipelines, Edge & IoT devices, y AI workloads. El patrón de free vs. enterprise pathways persiste, con pricing data ausente del KB y rastreable solo fuentes externas. (2) **Free vs. enterprise feature gap**: El free "Get started" pathway carece de features y support disponibles en el enterprise pathway, que requiere contactar sales. This crea una situación donde la conectividad básica es free pero advanced features requieren engagement sales. (3) **Pricing transparency**: Tailscale KB contains no pricing data — any cost model must pull from out-of-KB sources, making difficile assess total cost of ownership sin investigación externa. (4) **Identity provider dependency**: While basic tailnet operations don't require a separate identity provider, advanced features y enterprise pathways pueden depender de external identity management systems. (5) **Resource permission granularity**: Granular resource permissions están disponibles, pero el vault must track the distinction between autoservicio y enterprise pathways para accurate access modeling. (6) **Zero-trust connectivity claim**: Assessment whether the zero-trust connectivity claim holds across all expansion points (subnet routers, exit nodes, Docker, Edge/IoT) o si algunas superficies requieren additional trust assumptions. Todos los átomos cumplen la regla mínima de 2 enlaces wikilink por átomo y referencian fuentes en sources/.

## Actualización 2026-12-20
1 nuevo átomo del 20 de diciembre de 2026 documenta Tailscale docs: actualización menor sobre automaciones y acceso management a través de roles de usuario. Los átomos confirman que Tailscale replaces legacy VPN/SASE/PAM con conectividad identidad-driven. El patrón de free vs. enterprise pathways persiste, con pricing data ausente del KB y rastreable solo fuentes externas. Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.

## Actualización 2026-12-21
5 nuevos átomos del 20 de diciembre de 2026 (procesados en la refinery run de 2026-12-21) documentan Tailscale docs: expandir tu tailnet, gestión de organización y configuración de roles. Los átomos confirman que Tailscale replaces legacy VPN/SASE/PAM con conectividad identidad-driven, conectando equipos remotos, entornos multi-cloud, pipelines CI/CD, dispositivos Edge & IoT y cargas de trabajo AI. El patrón de free vs. enterprise pathways persiste, con pricing data ausente del KB y rastreable solo fuentes externas. Los nuevos átomos cubren: (1) **Expand your tailnet**: Extensión del tailnet mediante configuración de recursos y roles de acceso. (2) **Manage your organization**: Gestión de información de contacto, configuración de planes y ajustes de cuenta. (3) **Manage your tailnet**: Configuración de políticas de acceso y permisos granulares dentro del tailnet. (4) **Resources and reference**: Recursos adicionales y documentación de referencia para configuración avanzada. Todos los átomos cumplen la regla mínima de 2 enlaces wikilink por átomo y referencian fuentes en sources/.
