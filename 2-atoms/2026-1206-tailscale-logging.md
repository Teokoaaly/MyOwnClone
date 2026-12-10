---
id: 2026-1206-tailscale-logging
type: atom
certainty: solid
sources: [sources/2026-12-06-tailscale-com-4441c10e6b.md]
links: ["[[2026-1105-tailscale-sexta-captura-sin-cifras-de-precio-ni-plan]]", "[[2026-1101-tailscale-gestion-de-dispositivos-y-autenticacion-por-identidad]]"]
---

## Claim

La sección "Expand your tailnet" incluye **logging overview** con la frase: *"Understand Tailscale's logging infrastructure"*. Tailscale proporciona infraestructura de logging para visibilidad operativa del tráfico y eventos del tailnet, complementando el acceso y control de dispositivos cubiertos en otros átomos.

## Why It Matters

La infraestructura de logging permite a los equipos auditar el tráfico del tailnet, diagnosticar problemas de conectividad y mantener registros de seguridad para cumplimiento normativo. A diferencia de la gestión de dispositivos (documentada en [[2026-1101-tailscale-gestion-de-dispositivos-y-autenticacion-por-identidad]]), el logging se enfoca en la visibilidad del tráfico y eventos del sistema, no en el control de aprobación o ciclo de vida de nodos. Esta separación entre acceso, control y observabilidad es esencial para equipos que operan tailnets en producción y necesitan trazas de auditoría sin exponer configuraciones sensibles.

## [FRICTION]

N/A — no contradice átomos existentes. El atom [[2026-1105-tailscale-sexta-captura-sin-cifras-de-precio-ni-plan]] confirma la ausencia de precios en la KB, y este átomo describe una capa de observabilidad distinta a la gestión de acceso o autenticación. Ambas afirmaciones son compatibles: la falta de cifras de coste no invalida la existencia de infraestructura de logging, que es una característica operativa independiente de la modelo de precios.

> El atom [[2026-1101-tailscale-gestion-de-dispositivos-y-autenticacion-por-identidad]] trata sobre el control de acceso, aprobación de dispositivos y ciclo de vida. Este átomo sobre logging trata sobre visibilidad del tráfico y auditoría —dos capas distintas del producto que pueden operar de forma independiente.