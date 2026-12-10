---
id: 2026-12-05-hetzner-api-redes
type: atom
certainty: solid
sources: [sources/2026-12-05-hetzner-cloud.md]
links: ["[[2026-1023-hetzner-api-cli-e-integraciones-iac]]", "[[2026-1023-hetzner-firewalls-estatales-sin-coste-adicional]]"]
---

## Claim

Hetzner Cloud ofrece **API REST y herramienta CLI** para gestión automática de la infraestructura, permitiendo operaciones de creación, configuración y monitorización de servidores, redes y firewalls de forma programática. Las redes privadas enable comunicación entre servidores sin exposición pública, y los firewalls stateful bloquean tráfico no deseado basándose en reglas definidas.

## Why It Matters

El acceso programático es esencial para flujos de trabajo de IaC (Terraform, Ansible, scripts propios) y orquestación en CI/CD. Las redes privadas y firewalls stateful permiten arquitecturas seguras donde bases de datos u otros servicios quedan aislados del internet público, accesibles solo a través de la red privada — un patrón común en despliegues de clusters Kubernetes y configuraciones de multi-tier.

## [FRICTION]

> [[2026-1023-hetzner-api-cli-e-integraciones-iac]] ya documentó la disponibilidad de la API y CLI; el presente átomo fecha la observación a la captura actual sin añadir nuevos claim técnicos. La adición de información sobre redes y firewalls extiende el scope del átomo existente, pero no contradice nada de lo ya registrado.

---