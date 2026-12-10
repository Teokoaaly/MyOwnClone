---
id: 2026-1105-r2-el-catalogo-de-la-plataforma-incluye-productos-de-seguridad-sin-atomizar
type: atom
certainty: solid
sources: [sources/2026-11-05-cloudflare-r2-storage.md]
links: ["[[2026-1102-r2-ecosistema-plataforma-que-se-vende-junto]]", "[[2026-1105-r2-quinta-captura-de-la-url-sin-cambio-de-contenido]]", "[[2026-1031-cloudflare-r2-storage]]"]
---

## Claim
El pie de la página de producto de R2 no lista solo primitivas de storage y cómputo: en el render reducido de la quinta captura (2026-11-05) el catálogo de Cloudflare aparece completo y en formato "una etiqueta por línea", incluyendo una sección **Security** (DDoS Protection, Rate Limiting, SSL, Turnstile, WAF, Magic Transit, Client-Side Security, Bot Management) y una sección **SASE / Zero Trust** (SASE, Access, CASB, SaaS and cloud posture, Data Loss Prevention, Gateway, Browser Isolation, WAN, Email Security) que el vault **no tenía atomizadas**: ningún átomo del corpus recogía CASB, DLP, Browser Isolation, WAN, Email Security, Magic Transit, Bot Management ni Client-Side Security. En la misma captura la sección AI añade **Agents — Build stateful AI agents** junto a AI Gateway, AI Search, Vectorize y Workers AI, y Network & Content Delivery añade CDN, DNS, Load Balancing, TURN / SFU y Analytics.

## Why It Matters
El átomo del ecosistema ([[2026-1102-r2-ecosistema-plataforma-que-se-vende-junto]]) cubría solo la mitad de almacenamiento y cómputo del catálogo (KV, Queues, Durable Objects, D1, Hyperdrive, K2, Artifacts, Basin, Workers, Vectorize). Esta captura documenta que **la página de R2 es también un índice del catálogo comercial de Cloudflare**, y que ese índice incluye una capa de seguridad y posture (CASB, DLP, Browser Isolation, WAN, Email Security, Turnstile, WAF, Magic Transit) que es exactamente la superficie que el hilo de infraestructura barata marca como deficiency en los proveedores del tramo barato — donde "ninguno de los que lo cruzan publica SLA con créditos, GDPR/ISO 27001 ni specs comparables" y donde la postura de privacidad e identidad es un eje abierto ([[2026-1031-cloudflare-r2-storage]]).

La lectura operativa: un mismo proveedor cubre hoy **almacenamiento, cómputo serverless, catálogo de datos, analítica vectorial y seguridad**, lo que convierte a Cloudflare en el candidato natural del eje "vía de proveedor único" del vault, pero también significa que el coste no se reduce a una factura de storage: cada primitiva añade su propio eje de cobro por uso (requests, dimensiones consultadas, GB, operaciones de clase A/B). Todo ese catálogo es **un listado de una etiqueta por línea, sin precios ni specs**: la captura no permite citarlos como cifras, solo como inventario de productos.

## Nota
Es un delta de render, no de precio: el catálogo también aparecía en las capturas del 11-01 al 11-04, pero el vault nunca lo atomizó por separado, así que este átomo lo recupera del mismo contenido, no de una novedad del 11-05. La confirmación del 11-05 es que **el catálogo sigue igual en la quinta captura** (ver [[2026-1105-r2-quinta-captura-de-la-url-sin-cambio-de-contenido]]), lo que lo convierte en inventario estable y citable.
