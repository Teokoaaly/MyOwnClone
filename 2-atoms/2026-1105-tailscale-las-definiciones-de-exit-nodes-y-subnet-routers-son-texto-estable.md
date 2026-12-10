---
id: 2026-1105-tailscale-las-definiciones-de-exit-nodes-y-subnet-routers-son-texto-estable
type: atom
certainty: solid
sources: [sources/2026-11-05-tailscale-docs.md]
links: ["[[2026-1101-tailscale-exit-nodes-para-sacar-todo-el-trafico-por-un-nodo]]", "[[2026-1101-tailscale-subnet-routers-para-alcanzar-subredes-sin-publicar-puertos]]", "[[2026-1105-tailscale-los-titulos-y-descripciones-se-funden-en-cuatro-lineas-enlazadas]]"]
---

## Claim
Las dos frases que definen las funciones de red de Tailscale en la sección "Expand your tailnet" aparecen **literalmente idénticas** en la sexta captura (2026-11-05): *"Use subnet routers to give devices outside your local network access to services within specific subnets. Extend your private network with Tailscale."* y *"Route all internet traffic through a specific device on your network."* Es la **sexta** captura que las contiene con la misma redacción, ahora con el texto fundido dentro del enlace (`[**Subnet routers** \\ \\n \\ …](https://tailscale.com/docs/features/subnet-routers)`) en lugar de separado del enlace. Se mantiene además el reparto de 6 entradas de la sección (Subnet routers, Exit nodes, Docker, Logging overview, Integrations, Automations) y los destinos `/docs/features/subnet-routers`, `/docs/features/exit-nodes`, `/docs/features/containers/docker`, `/docs/features/logging`, `/docs/integrations`, `/docs/automations`.

## Why It Matters
Confirma que esas dos definiciones son **texto de página y no artefacto de render**, que es el mismo argumento que sostiene [[2026-1101-tailscale-exit-nodes-para-sacar-todo-el-trafico-por-un-nodo]] y [[2026-1101-tailscale-subnet-routers-para-alcanzar-subredes-sin-publicar-puertos]] pero con un dato nuevo: sobreviven intactas a un render en el que las 18 entradas han cambiado de estructura por completo (fundidas en cuatro líneas enlazadas). Esto separa definitivamente dos clases de señal en este corpus: **el texto de las descripciones es estable y citable**, mientras que **la forma del enlace, el badge y la presencia de banners/Ask AI son render y no deben citarse como propiedades del producto**. Regla operativa derivada: para el eje de red del vault (exit node como punto de salida único y auditable; subnet router como sustituto de publicar puertos), se puede citar estas dos frases con la certeza de que son de la página, pero sigue faltando todo lo operativo —rutas anunciadas, protocolos, límites, número de nodos y coste de ancho de banda—, que solo está en las páginas concretas que el índice promete y que aún no se han capturado.
