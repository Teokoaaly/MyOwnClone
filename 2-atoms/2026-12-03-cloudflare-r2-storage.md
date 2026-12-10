---
id: 2026-12-03-cloudflare-r2-storage
type: atom
certainty: solid
sources: [sources/2026-12-03-cloudflare-r2-storage.md]
links: ["[[2026-1107-r2-rompe-bloqueo-vendedor]]", "[[2026-11-09-r2-sin-coste-de-egress]]"]
---
## Claim
R2 ofrece almacenamiento de objetos escalable, duradero y asequible con API compatible con S3, sin cargos por egresos y capacidades de migración progresiva, lo que permite integrarse nativamente con Workers y acceder a los datos desde cualquier proveedor de nube sin penalización económica.

## Why It Matters
Al eliminar los costos de egreso y ofrecer API S3-compatible, R2 permite a las organizaciones migrar o multi-home su storage entre proveedores sin reescribir código, reduciendo el vendor lock-in y haciendo que los datos sean portátiles para flujos de trabajo de IA, ML y aplicaciones globales. El catálogo Iceberg integrado añade capacidades de query SQL sobre datos almacenados.

## [FRICTION]
La afirmación de "no cargos por egresos" requiere validación contra [[2026-1031-r2-egress-cero-contrasta-con-egress-de-workers]] que documenta una posible diferencia entre la exención de egresos de R2 y otros productos de la plataforma (Workers/red). Ambas no pueden ser simultáneamente correctas sin aclaración sobre el alcance de la exención.

## Related
- [[2026-12-01-r2-lock-in]]: Vendor lock-in elimination through R2's neutral storage model
- [[2026-1107-r2-rompe-bloqueo-vendedor]]: R2 rompe el vendor lock-in al permitir acceso neutral desde cualquier proveedor
- [[2026-11-09-r2-sin-coste-de-egress]]: R2 no cobra por egresos - desvinculado del coste de transferencia
- [[2026-1031-r2-api-compatible-s3-cambio-de-endpoint]]: API compatible con S3 como replacement drop-in
- [[2026-12-01-r2-migracion-progresiva]]: Migración progresiva desde proveedores de storage legacy