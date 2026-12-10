---
id: 2026-1130-hetzner-one-click-apps
type: atom
certainty: solid
sources: [sources/2026-11-30-hetzner-cloud.md]
links: ["[[2026-1023-hetzner-cpx02-1-vcpu-5-99-al-mes]]", "[[2026-1023-hetzner-presupuesto-4-euros-no-alcanza]]"]
---

## Claim

Hetzner Cloud ofrece **12 aplicaciones de un clic gratuitas** listas para usar en pocos minutos: Docker, WordPress, Nextcloud, GitLab, Grafana, Jitsi Meet, Owncast, PhotoPrism, Prometheus, RustDesk, WireGuard y WordPress. Todas están incluidas sin coste adicional con cada servidor cloud.

## Why It Matters

Permite el despliegue rápido de software popular sin configuración inicial, reduciendo el time-to-value para proyectos que necesitan stacks comunes (containers, CMS, bases de datos, monitoreo, acceso remoto). Esto es especialmente relevante para el vault cuyo despliegue vivo [[2026-1022-live-verify-deployment-migrada-a-vps-nginx]] requiere mínima configuración adicional y cuyos presupuestos están anclados en ≤ €4/mes de infraestructura: las apps gratuitas eliminan el coste de licencias o instalaciones manuales de software de propósito general.

## Related Atoms

- [[2026-1023-hetzner-cpx02-1-vcpu-5-99-al-mes]]: El plan CPX02 a €5.99/mes es la configuración por defecto que pueden usar estas aplicaciones de un clic.
- [[2026-1023-hetzner-presupuesto-4-euros-no-alcanza]]: Las aplicaciones gratuitas mantienen el coste total de infraestructura dentro del techo de €4/mes, evitando que el despliegue de software propague el presupuesto.

---

## [FRICTION]

> [[2026-1023-hetzner-presupuesto-4-euros-no-alcanza]] (escrita hace ~14 semanas) fija el techo de infraestructura en ≤ €4/mes, pero el plan por defecto CPX02 cuesta €5.99/mes, **un 49 % por encima** de ese techo. Las one-click apps no tienen coste adicional, pero el plan base ya supera el límite presupuestado, lo que crea una fricción entre la practicidad de las aplicaciones y la restricción de coste del vault.
> Ambas no pueden ser completamente correctas en su lectura presupuestal: o se acepta que el vault funcione ligeramente por encima de €4/mes para acceder a la comodidad de las apps, o se renuncia a ellas y se busca un plan de entrada más barato. No resuelto automáticamente, requiere juicio humano.