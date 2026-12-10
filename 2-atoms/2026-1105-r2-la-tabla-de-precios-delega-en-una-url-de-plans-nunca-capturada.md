---
id: 2026-1105-r2-la-tabla-de-precios-delega-en-una-url-de-plans-nunca-capturada
type: atom
certainty: solid
sources: [sources/2026-11-05-cloudflare-r2-storage.md]
links: ["[[2026-1104-r2-tabla-de-precios-sin-cambios-en-cuarta-captura-del-slug]]", "[[2026-1031-cloudflare-r2-storage]]", "[[2026-1102-r2-ecosistema-plataforma-que-se-vende-junto]]"]
---

## Claim
El bloque de precios de la página de producto de R2 no es la fuente canónica de precios: se presenta como resumen y remite explícitamente a otra URL — "**R2 Pricing — Object storage without egress fees. [View Storage & Data pricing details](https://www.cloudflare.com/plans/#developer-platform/storage)**". Esa URL (`cloudflare.com/plans/#developer-platform/storage`) **no figura en `sources/`**: el vault nunca ha capturado la página de planes de Cloudflare, de modo que toda la tabla de precios de R2 del corpus proviene de una **página de producto/marketing**, no de la página oficial de precios. Es la quinta captura consecutiva que muestra ese mismo enlace de delegación.

## Why It Matters
Afecta a cómo debe citarse el precio de R2 en el vault. Las cifras ($0.015 / GB-month, $4.50 / million requests, $0.36 / million requests, $0.01 / GB-month, $9.00 / million requests, $0.90 / million requests, $0.01 / GB) son **literales y estables** —ver [[2026-1104-r2-tabla-de-precios-sin-cambios-en-cuarta-captura-del-slug]]—, pero provienen de un render de marketing que además **no define** qué incluye cada clase de operación ni publica límites o cuotas, tal como ya deja abierto [[2026-1104-r2-tabla-de-precios-sin-cambios-en-cuarta-captura-del-slug]]. La consecuencia operativa para el objetivo de infraestructura barata ([[2026-1031-cloudflare-r2-storage]]) es que el R2 debe cotizarse contra el competidor **con la reserva de que su tabla oficial aún no se ha contrastado**: hasta que exista una captura de `cloudflare.com/plans/#developer-platform/storage`, el vault sabe qué dice la página de producto, no qué garantiza la página de precios.

La segunda mitad del catálogo de la captura reinforces lo mismo desde otro lado: los precios de R2 conviven en el mismo documento con el resto de primitivas de la plataforma —KV, Queues, Durable Objects, D1, Hyperdrive, K2, Artifacts, Basin, Vectorize, Workers— que comparten el mismo esquema de venta por uso ([[2026-1102-r2-ecosistema-plataforma-que-se-vende-junto]]). Ese listado funciona como **catálogo de plataforma**, no como ficha técnica de producto: encaja con la exención de egreso como argumento de venta, pero no con una ficha de límites.
