--- 
id: 2026-12-05-aiven-pricing-feature-availability 
type: atom 
certainty: tentative 
sources: [sources/2026-12-05-aiven-pricing.md] 
links: ["[[2026-12-04-aiven-pricing-philosophy]]", "[[2026-1103-aiven-la-tabla-de-features-marca-todo-incluido-pero-las-tarjetas-de-plan-lo-desmenten]]"] 
--- 

## Claim

Aiven's PostgreSQL plan cards explicitly state feature availability per tier: Free and Developer cards declare "No integrations or connection pooling," while Hobbyist, Startup, Business, and Premium cards do not include this restriction in their headline text. The cross-plan feature matrix table renders with empty cells for most feature rows (connection pooling, VPC peering, replica access, database forks, seamless upgrades, one-click upgrades, extensions, performance graphs, real-time backups), but the plan card descriptions provide the only explicit yes/no rulings. Dynamic disk sizing is marked "Not available" for Free/Developer/Hobbyist and "Available at an additional cost" for Startup/Business/Premier. PITR retention increases with plan tier: Single backup only for disaster recovery on Free/Developer/Hobbyist, 2 days on Startup, 14 days on Business, 30 days on Premium. Cloud/region selection scales from "Limited" (Free/Developer) to Hobbyist (DigitalOcean, Google Cloud, OVH) to Startup and above (6 clouds including AWS, Azure, UpCloud).

## Why It Matters

Users selecting a plan based on the feature matrix table alone may misinterpret empty cells as "included in all plans," when the plan cards are the authoritative source for connection pooling and integration availability. This matters for applications requiring connection pooling (pgbouncer): Free and Developer plans are excluded, making Hobbyist ($12/month) the entry tier for that capability. The PITR retention gradient also influences disaster recovery planning, with a 150x difference between Free's single-backup-only model and Premium's 30-day point-in-time restore. Cloud/region flexibility is a key differentiator: workloads tied to specific cloud providers must Hobbyist-upgrade minimum, and multi-cloud deployments become feasible only at the Startup tier and above.

## [FRICTION]

> [[2026-1103-aiven-la-tabla-de-features-marca-todo-incluido-pero-las-tarjetas-de-plan-lo-desmenten]] claims the feature table marks connection pooling, read-only replica access, multiple logical databases, database forks, VPC peering, seamless upgrades, and one-click upgrades as present across all six columns, while the plan cards for Free and Developer explicitly state "No integrations or connection pooling." Both claims reference the same 2026-12-05 capture source, but the atom vecchio asserts a "yes" universal reading of the table cells, whereas this atom reads the plan card text as the limiting constraint. The friction stands: the table's empty cells and the plan cards' explicit denials cannot both be entirely correct without a clarified reading rule — either the table marks availability and the card merely cautions, or the table's emptiness means "not highlighted/featured" rather than "included."

## 2026-12-05 — initial capture

Source: `sources/2026-12-05-aiven-pricing.md`. Feature availability: Free and Developer cards state "No integrations or connection pooling"; Hobbyist adds DigitalOcean/Google Cloud/OVH cloud access; Startup and above unlock 6-cloud selection, HA, extended PITR retention, and dynamic disk sizing at additional cost. The feature matrix table renders empty cells for most feature rows, creating ambiguity about whether those features are available or merely not highlighted on the plan cards.