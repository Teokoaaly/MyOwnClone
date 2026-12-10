---
id: 2026-11-09-tailscale-docker
type: atom
certainty: solid
sources: ["sources/2026-11-09-tailscale-com-kb.md"]
links: ["[[2026-11-09-tailscale-platform]]", "[[2026-11-09-tailscale-integrations]]"]
---

## Claim
Tailscale dentro de containers Docker permite conectar aplicaciones containerizadas a la red tailnet usando la imagen oficial o la integración nativa, sin necesidad de exponer puertos.

## Why It Matters
Los servicios basados en containers a menudo necesitan comunicarse con otros servicios internos o externos de forma segura; Tailscale en Docker provee networking Zero Trust sin modificar la imagen de la aplicación ni requerir privilegios adicionales.

## [FRICTION]
> Ninguno identificado al momento.