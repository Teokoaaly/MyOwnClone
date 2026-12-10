---
id: 2026-1106-hetzner-caracteristicas-principales
type: atom
certainty: solid
sources: [sources/2026-11-06-hetzner-cloud.md]
links: ["[[2026-1105-hetzner-septima-captura-capa-estatica-identica]]", "[[2026-1023-hetzner-api-cli-e-integraciones-iac]]"]
---

## Claim

Hetzner Cloud expone una **API REST developer-friendly y una CLI** para la gestión completa de la infraestructura cloud, con integraciones para lenguajes de programación (**Python**, **Go**) y frameworks de gestión (**Ansible, Terraform, Kubernetes**), permitiendo un alto grado de automatización e integración, por ejemplo en pipelines de CI/CD. La página describe asimismo las **Networks** (comunicación entre servidores por red privada, topologías complejas, casos como un clúster Kubernetes o una base de datos no accesible públicamente) e **Images** (Ubuntu, Debian, Fedora y otras distribuciones Linux). Los **Firewalls** stateful están disponibles sin coste adicional y pueden asignarse a tantos servidores como se desee. El catálogo de **Images** incluye Ubuntu, Debian, Fedora y otras distribuciones Linux.

## Why It Matters

La disponibilidad de una API completa y CLI, junto con integraciones para herramientas de IaC como Terraform y Ansible, convierte a Hetzner Cloud en una plataforma viable para flujos de trabajo de automatización y despliegue propio. La red privada (Networks) permite arquitecturas donde la base de datos u otros componentes permanecen sin exposición pública, lo cual es crítico para la seguridad. Los Firewalls stateful sin coste adicional reducen la superficie de ataque sin incrementar el presupuesto. La variedad de Images (Ubuntu, Debian, Fedora) garantiza compatibilidad con la mayoría de los stacks de desarrollo. Este bloque de features se repite literalmente en todas las capturas de la serie desde el 2026-10-22, lo que confirma su estabilidad como oferta central de Hetzner.

## Nota de verificación

La captura del 2026-11-06 reproduce el bloque de features identicamente a el 2026-11-05, el 2026-11-04 y el 2026-11-03. Los componentes —API REST + CLI, integraciones Python/Go/Ansible/Terraform/Kubernetes, Networks, Firewalls stateful sin coste adicional, Images (Ubuntu/Debian/Fedora)— no han sufrido variaciones a través de siete capturas consecutivas. El único cambio observable entre capturas son los parámetros de versión de assets en las URLs de los recursos cargados, que son cosméticos y no afectan al contenido funcional de la página.

---