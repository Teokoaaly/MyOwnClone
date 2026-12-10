---
id: 2026-1110-aiven-pitr-y-poliza-de-backup-por-plan
type: atom
certainty: solid
sources: [0-raw/archive/2026-11-10-aiven-pricing.md]
links: ["[[2026-1109-aiven-precio-todo-incluyente]]", "[[2026-1102-aiven-sla-99-99-solo-desde-el-plan-startup]]", "[[2026-1103-aiven-la-tabla-de-features-marca-todo-incluido-pero-las-tarjetas-de-plan-lo-desmenten]]"]
---

## Claim

Las políticas de PITR (point-in-time recovery) y backup varían significativamente por plan en Aiven: los planes Free, Developer y Hobbyist incluyen solo backup simple (single backup) sin recuperación point-in-time; el plan Startup mantiene backup simple; el plan Business ofrece 2 días de retención de PITR; y el plan Premium incluye 30 días de PITR. Esta escalera de capacidad de recuperación es un factor diferenciador clave entre los planes de entrada y los de nivel empresarial.

## Why It Matters

Para el vault, las implicaciones operativas son claras: los planes Free-Startup dependen de backup simple, lo que significa que la restauración a un punto en tiempo específico no está garantizada y requeriría gestión manual de backups externas. El salto a Business ($180/mes) introduce 2 días de PITR, que es el punto de entrada para operaciones que requieren recuperación a momentos concretos. Premium ($270/mes) añade 30 días, cumpliendo con requisitos de cumplimiento normativo. La discontinuidad entre "backup simple" (Free-Startup) y "PITR de 2 días" (Business) significa que equipos que necesiten capacidades de recuperación temporizada deben cambiar de plan independientemente de sus requisitos de recursos.

## [FRICTION]

> [[2026-1102-aiven-sla-99-99-solo-desde-el-plan-startup]] establece que el SLA de 99.99% solo está disponible desde Startup, pero la política de backup/PITR no sigue la misma escalera: Startup tiene "single backup only" mientras que Business tiene 2 días y Premium tiene 30 días. Esto sugiere que el SLA y la política de backup son decisiones de producto independientes, no escaleras coordinadas. Para usuarios que requieren tanto SLA alto como PITR, el punto de entrada combinado es Startup ($75) + upgrade a Business ($180) = $255/mes mínimo, lo que es un costo combinado que la afirmación aislada de "SLA desde Startup" no hace explícito.

> [[2026-1103-aiven-la-tabla-de-features-marca-todo-incluido-pero-las-tarjetas-de-plan-lo-desmenten]] documente que las features "empty" rows no significan "included in all plans". La tabla PITR confirma este patrón: Free-Startup-Developer-Hobbyist tienen PITR "single backup only" sin matices, mientras que Business y Premium añaden retención — patrón consistente de inclusión escalonada, no omission accidental.