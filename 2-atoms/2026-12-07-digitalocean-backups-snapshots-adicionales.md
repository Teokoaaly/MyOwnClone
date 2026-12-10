---
id: 2026-12-07-digitalocean-backups-snapshots-adicionales
type: atom
certainty: solid
sources: [sources/2026-12-07-digitalocean-droplets-pricing.md]
links: ["[[2026-1101-digitalocean-backups-por-porcentaje-y-snapshots-006-por-gb]]", "[[2026-1102-digitalocean-la-transferencia-incluida-escala-con-el-plan-de-500-a-11-000-gib]]"]
---

## Claim
La tabla "Additional product pricing" publica dos líneas de coste anexas al Droplet: **Backup**, elegible entre un modelo **por porcentaje del coste del Droplet —20 % (semanal) o 30 % (diario)** y un modelo **por uso desde $0.01/GiB al mes**, con frecuencias de hasta cada 4 horas y retención de 3 días a 6 meses; y **Droplet Snapshots a $0.06/GB al mes**.

## Why It Matters
Es la partida que el thread de hosting barato ya identificó como **la que más se paga dos veces** —el backup no viene con el servidor en unos proveedores y se cobra como extra en otros— y aquí la cifra tiene dos efectos distintos según la arquitectura. Con el stack vivo corriendo sobre un único VPS, un backup semanal al 20 % del precio del Droplet significa que **el 20 % del coste del servidor se paga dos veces**: una por la máquina y otra por poder deshacerla, y ese porcentaje es proporcional al tamaño del plan, no al volumen de datos que MyOwnClone almacena. El modelo por uso ($0.01/GiB/mes) rompe esa proporcionalidad y es la cifra que de verdad debe compararse con el almacenamiento de clones, donde el coste dominante no es el disco sino el número de versiones retenidas. Y el snapshot a $0.06/GB/mes es relevante porque es el precio de referencia para el backup de la base de datos: con una Postgres de producción de varios GB, un snapshot diario es ya una partida mensual del mismo orden que el VPS. La comparación con el tramo barato del vault es directa: BuyVM cobra los backups automáticos al 10 % del precio base y regala 5 snapshots, de modo que **el 20 % de DO es el doble del 10 % de BuyVM sobre un plan de entrada que ya es seis veces más caro**.

## [FRICTION]
> [[2026-1101-digitalocean-backups-por-porcentaje-y-snapshots-006-por-gb]] describe la misma tabla "Additional product pricing" con backup al 20 %/30 % y snapshot a $0.06/GB, fuente de las capturas del 11-01 y 11-03. Esta captura del 12-07 confirma la redacción idéntica: "Percentage-based Backups, set at 20% (Weekly) or 30% (Daily) of Droplet cost. Usage-based plans start at $0.01/GiB per month and offer highly flexible frequencies (up to every 4 hours) and custom retention periods (3 days to 6 months)" y "Droplet Snapshots $0.06/GB per month". **Backup al 20 %/30 % y snapshot a $0.06/GB quedan re-verificados** con datos frescos. No hay contradicción — solo consistencia reiterada a través de múltiples capturas.

---