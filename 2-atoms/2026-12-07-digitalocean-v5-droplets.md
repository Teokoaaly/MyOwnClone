---
id: 2026-12-07-digitalocean-v5-droplets
type: atom
certainty: solid
sources: [sources/2026-12-07-digitalocean-droplets-pricing.md]
links: ["[[2026-1101-digitalocean-v5-droplets-precios-por-hora-y-sin-techo-de-672-horas]]", "[[2026-1101-digitalocean-facturacion-por-segundo-con-minimo-de-60-segundos]]"]
---

## Claim
Los **v5 Droplets** (5ª gen AMD EPYC, "hasta un 30 % más de rendimiento por núcleo" según pruebas internas de DigitalOcean) permiten elegir **vCPU, memoria y disco de forma independiente** y se cotizan **solo por hora de uso**. La página da cuatro puntos de partida por workload: **$0.024/hora** (1 vCPU / 1 GB, CPU compartida, "Agentic Platforms & AI/ML tooling"), **$0.052/hora** (2 vCPU / 4 GB, compartida, "Bursty data pipelines"), **$0.181/hora** (4 vCPU / 16 GB, General Purpose con CPU dedicada, "High-traffic web apps & APIs") y **$0.36/hora** (8 vCPU / 32 GB, General Purpose, "Large-scale, high-throughput services"), escalando hasta **64 vCPU y 512 GB en un solo Droplet**.

## Why It Matters
Los v5 rompen la lógica de "familia" del catálogo clásico y la sustituyen por **precio de configuración**, lo que los convierte en el modelo más cercano al que el vault necesita para un stack elástico: se puede pagar por el dimensionado real en vez de aceptar el bundle. Pero la aritmética es demoledora para el presupuesto: **$0.024/hora son ~$17,28 al mes a 720 h**, casi cinco veces el plan de entrada de $4.00 que ofrece la misma empresa, y el único perfil que serviría al stack real de MyOwnClone (4 vCPU / 16 GB dedicados) cuesta **$0.181/hora ≈ $130/mes a 720 h**. Es decir: **la granularidad de v5 es comprable solo si el servidor está casi siempre apagado**, y su valor para el vault no es como host de producción sino como **nodo auxiliar efímero para pre-procesamiento y workers**, por el que la propia página recomienda "run CPU pre-processing alongside GPU fleets". En eso es directamente comparable con el modelo de GPU por segundo que ya tiene medido el vault en Lambda, y con el salto a CPU dedicada que en Hetzner costaba ×6,70: aquí la CPU dedicada se compra por hora, sin el salto de catálogo.

## [FRICTION]
> [[2026-1101-digitalocean-v5-droplets-precios-por-hora-y-sin-techo-de-672-horas]] describe los v5 Droplets con los mismos cuatro puntos de partida por hora ($0.024, $0.052, $0.181, $0.36) y la misma escalabilidad a 64 vCPU / 512 GB. Esta captura del 12-07 confirma la redacción idéntica y los mismos precios por hora, pero la captura del 11-03 redujo todo a "..." eliminando estos datos valiosos. La confirmación útil es doble: la promesa de "compute-intensive video/audio transcoding, agentic platforms, AI/ML tools" sigue siendo el encuadre de la página (con el añadido de "agentic platforms", que ya estaba en las del 11-01 y 11-02), y el claim de "5th Gen AMD EPYC" permanece sin el símbolo de marca (™) que sí aparecía en las capturas anteriores — un detalle de render, no un cambio de producto. La exención de los v5 del techo de 672 horas sigue sostenida por esta y capturas previas.

---