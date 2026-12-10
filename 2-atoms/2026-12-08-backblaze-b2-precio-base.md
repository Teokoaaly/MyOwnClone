---
id: 2026-12-08-backblaze-b2-precio-base
type: atom
certainty: solid
sources: [sources/2026-12-08-backblaze-cloud-storage-pricing.md]
links: ["[[2026-12-08-backblaze-b2-overdrive]]", "[[2026-12-03-backblaze-b2-precio-base]]"]
---

## Claim

Backblaze B2 cuesta **"Starts at $6.95/ TB / mo"** y la FAQ precisa el modo de facturación: "billed monthly, based on the amount of data stored per **byte-hour** over the last month at a rate of **$6.95/TB/30-days**"; además, "**First 10GB storage is always free**".

## Why It Matters

$6.95/TB/mes equivale a ~$0.0068/GB/mes, casi la mitad del $0.015/GB/mes de R2 que documenta [[2026-1031-cloudflare-r2-storage]]: **B2 es más barato por GB almacenado, R2 es más barato por GB descargado**. Para el caso de uso que importa en este vault —snapshots de Postgres como destino de backup externo barato— el almacenamiento es la línea que domina: 100 GB de snapshots mensuales en B2 salen a ~$0.68/mes, 1 TB a ~$6.95/mes, muy por debajo del suelo de €5.99/mes de [[2026-1023-hetzner-presupuesto-4-euros-no-alcanza]]. La línea "First 10GB storage is always free" significa que los primeros 10 GB no tienen coste de almacenamiento, lo que hace a B2 especialmente ventajoso para casos de uso con conjuntos de datos pequeños o medianos que benefician de la allowance gratuita antes de entrar en la tarifa por byte-hora.

## [FRICTION]

> [[2026-12-05-backblaze-b2-como-ganan]] afirma que Backblaze's specialized focus on core use cases (backup, archival, application storage) creates a narrowing of the feature set, y que workloads requiring outlier capabilities may find B2 insufficient without supplementing with additional services. Este átomo no contradice ese fricción — el precio de $6.95/TB y el 10 GB gratis son la base sobre la cual B2 sirve sus casos de uso principales, no una oferta universal. Both can be true: B2's pricing model is optimized for its three pillar use cases, and workloads outside those pillars may need complementary services, pero el precio base y la allowance gratuita siguen siendo competitivos dentro de su dominio designado.

## 2026-12-08 — captura actualizada

La captura del 2026-12-08 **confirma sin cambios** el precio: "Starts at **$6.95/ TB / mo**" y la FAQ de facturación "billed monthly, based on the amount of data stored per **byte-hour** over the last month at a rate of **$6.95/TB/30-días**". La línea "**First 10GB storage is always free**" aparece en esta captura completa de 2.934 palabras, re-validando la oferta después de que capturas parciales anteriores (como la del 11-03) la habían omitido por renderizado degradado. No aparece ninguna cifra de precio diferente de $6.95/TB en esta captura definitiva.