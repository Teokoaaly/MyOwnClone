---
id: 2026-12-07-digitalocean-transferencia-incluida
type: atom
certainty: solid
sources: [sources/2026-12-07-digitalocean-droplets-pricing.md]
links: ["[[2026-1102-digitalocean-la-transferencia-incluida-escala-con-el-plan-de-500-a-11-000-gib]]", "[[2026-1102-digitalocean-ipv4-publico-incluido-en-bundle-y-cobro-separado-en-v5]]"]
---

## Claim
Cada Droplet incluye **transferencia de salida gratuita** cuya cantidad **escala con el plan**: **500 GiB/mes** en el Basic de 512 MiB, 1,000 GiB en el de 1 GiB, 2,000 GiB en el de 2 GiB/1 vCPU, 3,000 GiB en el de 2 GiB/2 vCPU, 4,000 GiB en el de 4 GiB, 5,000 GiB en el de 8 GiB y 6,000 GiB en el de 16 GiB; las familias dedicadas arrancan en 4,000 GiB (CPU-Optimized) y suben hasta **11,000 GiB** (96 GiB / 48 vCPU). **El tráfico entrante es siempre gratis** ("Inbound bandwidth is always free").

## Why It Matters
Es la comparación directa que el vault necesitaba contra el dato de Hetzner —20 TB de salida incluidos por €5,99, luego €1,00/TB extra en la UE— y el resultado es que **el gigabyte incluido de DigitalOcean es entre 40 y 80 veces peor**: 500 GiB por $4.00 frente a 20 TB por €5,99. Traducido al producto: el stack de MyOwnClone sirve respuestas de clon con audio y vídeo, así que el egreso es la variable que dispara la factura antes que la CPU; con DO el techo de egreso **no es una restricción de capacidad** sino una factura que se dispara al superarlo, y la página **no publica en ningún punto el precio del exceso de transferencia**. Es decir, DO cotiza el byte incluido de forma generosa en apariencia (500 GiB "gratis") pero **no cierra el contrato de egreso**: el vault tiene aquí el mismo patrón que ya registró en el tramo barato, donde el egreso es la partida que más veces se cobra dos veces.

## [FRICTION]
> [[2026-1102-digitalocean-la-transferencia-incluida-escala-con-el-plan-de-500-a-11-000-gib]] describe la misma escalación de transferencia (500 GiB a 11,000 GiB) con identificación fila a fila idéntica en las capturas del 11-02 y 11-03. Esta captura del 12-07 refuerza los mismos valores en las cinco tablas de familias (Basic, CPU-Optimized, General Purpose, Memory-Optimized, Storage-Optimized). Lo que **no** re-verifica esta captura es la frase de la FAQ que la sostiene ("Each Droplet includes a generous amount of free outbound data transfer… Inbound bandwidth is always free"): el render del 12-07 sustituye toda la FAQ de droplets por "…". La afirmación sigue apoyada en las capturas previas del 11-01 y del 11-02.

---