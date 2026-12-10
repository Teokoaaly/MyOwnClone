---
id: 2026-12-02-data-azure
type: atom
certainty: solid
sources: [sources/2026-12-02-learn-microsoft-azure-architecture.md]
links: ["[[2026-12-02-secure-network]]", "[[2026-12-02-architecture-center]]"]
---

## Claim
Azure data solutions incluyen arquitecturas para lakehouses, data warehouse, y arquitecturas de lago de datos, con opciones como Microsoft Fabric, Azure SQL, PostgreSQL y servicios de datos en la nube que soportan desde analytics hasta IA/ML workloads.

## Why It Matters
Las decisiones sobre qué servicio de datos usar (Fabric, SQL, PostgreSQL, etc.) impactan directamente en la arquitectura de compute asociada, los costos de egress y la capacidad de soportar casos de uso de IA/ML en tiempo real o por lotes, haciendo que la capa de datos sea un factor crítico en el diseño global.

## [FRICTION]
> [[2026-12-02-compute-azure]] menciona instancias virtuales y containers para processamiento de datos, pero no especifica cómo esos workloads acceden a los datos en Fabric o Azure SQL de manera consistente: la nota de compute asume acceso genérico a datos mientras la de data describe servicios específicos, y ambas no pueden ser completamente correctas sin un puente arquitectónico explícito.
