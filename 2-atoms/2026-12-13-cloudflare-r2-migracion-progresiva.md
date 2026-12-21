---
id: 2026-12-13-cloudflare-r2-migracion-progresiva
type: atom
certainty: solid
sources: [0-raw/archive/2026-12-13-cloudflare-r2.md]
links: ["[[2026-12-01-r2-migracion-progresiva]]", "[[2026-11-30-r2-migracion-progresiva-mc]]"]
---

## Claim
R2 puede sitiar frente a un proveedor de almacenamiento de objetos legado y copiar objetos progresivamente a medida que son solicitados, tomando la complejidad fuera de gestionar la migración de datos.

## Why It Matters
La migración progresiva permite cambiar a R2 sin tener que gestionar una migración a gran escala de un solo golpe. R2 puede servir objetos desde el proveedor legado mientras progressively copia los objetos solicitados a R2. Esto elimina el riesgo y la complejidad de mover grandes volúmenes de datos de una sola vez, permitiendo una transición gradual que beneficia de los cero egresos de R2 inmediatamente.

## [FRICTION]
> [[2026-12-01-r2-migracion-progresiva]] documenta que "R2 puede sentarse en frente de su proveedor legado de almacenamiento de objetos y copiar progresivamente objetos según se solicitan". Esta nota presiona la creencia desde el lado de la operación: la captura del 2026-12-01 confirma el patrón de migración progresiva, y la captura del 2026-12-13 refuerza que esta capability se mantiene. Ambas pueden ser ciertas: el patrón de migración progresiva está documentado y consiste en que R2 sirva desde el proveedor legado mientras progressively copia. La consistencia a través del tiempo sugiere que esta no es una característica temporal sino un patrón de funcionamiento estable de R2.