---
id: 2026-1206-tailscale-subnet-routers
type: atom
certainty: solid
sources: [sources/2026-12-06-tailscale-com-4441c10e6b.md]
links: ["[[2026-1105-tailscale-sexta-captura-sin-cifras-de-precio-ni-plan]]", "[[2026-1101-tailscale-exit-nodes-para-sacar-todo-el-trafico-por-un-nodo]]"]
---

## Claim

La sección "Expand your tailnet" define los **subnet routers** con la frase explícita: *"Use subnet routers to give devices outside your local network access to services within specific subnets. Extend your private network with Tailscale"*. Los subnet routers importan rangos de red hacia el tailnet, distinguéndose de los exit nodes que exportan el egress del tailnet hacia internet.

## Why It Matters

Los subnet routers permiten acceder a recursos de red local que no tienen direcciones IP públicas ni están conectados directamente a internet, solo al tailnet. A diferencia de los exit nodes (ya documentados en [[2026-1101-tailscale-exit-nodes-para-sacar-todo-el-trafico-por-un-nodo]]), los subnet routers no enrutan todo el tráfico de salida sino que conceden acceso a subnets específicas, lo que los hace adecuados para servidores internos, bases de datos o servicios privados que deben permanecer aislados del egress público.

## [FRICTION]

N/A — no contradice átomos existentes. El atom [[2026-1105-tailscale-sexta-captura-sin-cifras-de-precio-ni-plan]] confirma la ausencia de precios en la KB, y este átomo solo describe la definición funcional de subnet routers extraída del índice de la captura. Ambas afirmaciones son compatibles: la falta de cifras de coste no impide documentar qué hace cada característica.

> [[2026-1101-tailscale-exit-nodes-para-sacar-todo-el-trafico-por-un-nodo]] define los exit nodes como *"Route all internet traffic through a specific device on your network"*. La distinción clave es que subnet routers **importan** rangos de red hacia el tailnet, mientras que los exit nodes **exportan** el egress del tailnet hacia internet. Ambas características coexisten en el mismo producto sin superposición funcional.