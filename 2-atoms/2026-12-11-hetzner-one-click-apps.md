---
id: 2026-12-11-hetzner-one-click-apps
type: atom
certainty: solid
sources: [sources/2026-12-11-hetzner-cloud.md]
links: ["[[2026-1023-hetzner-cpx02-1-vcpu-5-99-al-mes]]", "[[2026-1022-frontend-nextjs-vercel-sentry-posthog]]"]
---

## Claim

Hetzner Cloud ofrece **una selección de one-click apps gratuitos** para servidores inmediatos, incluyendo Docker CE, WordPress, Nextcloud, GitLab CE, Grafana, Jitsi Meet, Owncast, PhotoPrism, Prometheus, RustDesk y WireGuard, disponibles al momento del despliegue sin coste adicional.

## Why It Matters

Los planes de Hetzner incluyen de forma gratuita imágenes preconfiguradas de software popular, reduciendo el tiempo de despliegue de horas o días a minutos. Para el vault, esto significa que proyectos como Nextcloud o GitLab pueden ponerse en marcha sobre el CPX02 de referencia (€5,99/mes) sin necesidad de configuraciones manuales de stack, reduciendo el coste total de propiedad operativo y eliminando la dependencia de scripts de automatización externa para casos de uso estándar.

## [FRICTION]

> [[2026-1022-frontend-nextjs-vercel-sentry-posthog]] (escrita hace ~12 semanas) aborda el despliegue de aplicaciones frontend en Vercel con pipelines CI/CD propios, mientras que este átomo describe despliegues de un solo clic en Hetzner con imágenes preconfiguradas. Ambas pueden ser ciertas para contextos diferentes: el vault puede usar Vercel para frontend de aplicación y Hetzner para el VPS subyacente, o bien evaluar si los one-click apps de Hetzner satisfacen el caso de uso sin necesidad de Vercel. La fricción reside en si la comodidad del un solo clic compensa las limitaciones de personalización de las imágenes preconfiguradas frente al control total de un despliegue manual en Vercel —esta decisión depende del equipo y no puede resolverse automáticamente.
