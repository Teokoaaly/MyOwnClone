---
id: 2026-1206-tailscale-docker-integration
type: atom
certainty: solid
sources: [sources/2026-12-06-tailscale-com-4441c10e6b.md]
links: ["[[2026-1105-tailscale-sexta-captura-sin-cifras-de-precio-ni-plan]]", "[[2026-1101-tailscale-gestion-de-dispositivos-y-autenticacion-por-identidad]]"]
---

## Claim

La sección "Expand your tailnet" incluye **Docker** como característica: *"Explore how to use Tailscale inside Docker containers"*. Tailscale puede instalarse y ejecutarse dentro de contenedores Docker, permitiendo que los servicios containerizados se unan al tailnet sin requerir instalación separada en el host.

## Why It Matters

Ejecutar Tailscale dentro de Docker elimina la necesidad de abrir puertos públicos o configurar redes complejas para servicios containerizados. Los contenedores heredan la identidad del tailnet directamente, lo que simplifica la seguridad de microservicios, bases de datos y APIs alojadas en entornos Kubernetes o Docker Compose. Esta integración es especialmente relevante para flujos de CI/CD y despliegues efímeros donde la persistencia de configuración en el host es deseable.

## [FRICTION]

N/A — no contradice átomos existentes. El atom [[2026-1105-tailscale-sexta-captura-sin-cifras-de-precio-ni-plan]]documenta la ausencia de precios en la KB, y este átomo describe una característica técnica de integración con contenedores. Ambas afirmaciones son compatibles: la falta de datos de precio no invalida la existencia de la característica de integración con Docker, la cual es independiente de la estructura de precios de Tailscale.

> El atom [[2026-1101-tailscale-gestion-de-dispositivos-y-autenticacion-por-identidad]] cubre el control de acceso y el ciclo de vida de dispositivos, mientras que este átomo se centra en la integración de Tailscale con contenedores Docker. Los dos átomos abordan capas diferentes del producto (control de acceso vs. despliegue técnico) sin superposición ni contradicción.