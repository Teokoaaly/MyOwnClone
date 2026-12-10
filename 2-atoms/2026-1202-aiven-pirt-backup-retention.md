---
id: 2026-1202-aiven-pirt-backup-retention
type: atom
certainty: solid
sources: [sources/2026-12-02-aiven-pricing.md]
links: []
---

## Claim

PITR (point-in-time recovery) retention varies significantly across Aiven PostgreSQL plans: Free, Developer, and Hobbyist provide single backup only for disaster recovery. Startup offers 2 days of PITR. Business extends to 14 days. Premium provides 30 days of PITR, the most generous retention.

## Why It Matters

PITR retention creates a clear upgrade pressure gradient: workloads needing point-in-time recovery beyond 2 days must move from Startup to Business, and those needing 30-day recovery must select Premium. This incremental retention model maps directly to increasing monthly cost ($75 → $180 → $270) and represents a predictable upgrade path for growing production workloads.

## 2026-12-02 — initial capture

Source: `sources/2026-12-02-aiven-pricing.md`. PITR retention: Free/Developer/Hobbyist = single backup only (disaster recovery only). Startup = 2 days. Business = 14 days. Premium = 30 days. Free and Developer have no PITR capability beyond single backup.
