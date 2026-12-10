---
id: 2026-1202-aiven-sla-availability-matrix
type: atom
certainty: solid
sources: [sources/2026-12-02-aiven-pricing.md]
links: []
---

## Claim

SLA and high availability progression across Aiven PostgreSQL plans: Free, Developer, and Hobbyist have no SLA or high availability. Startup ($75/month) introduces 99.99% uptime SLA. Business ($180/month) adds high availability with automatic failover using 2 dedicated VMs. Premium ($270/month) adds a second standby node for high-availability continuity.

## Why It Matters

High availability is not an add-on configuration in Aiven but a plan-level feature. For MyOwnClone, this fixes the rule that no paying tenant can receive the 99.99% SLA without the database being on Startup or higher ($75/month = more than 18x the budget of ≤€4/month for Free). The SLA, PITR, and HA all appear at the same three escalation steps: Startup (basic), Business (enhanced), Premium (maximum), providing a consistent upgrade path for production workloads.

## 2026-12-02 — initial capture

Source: `sources/2026-12-02-aiven-pricing.md`. SLA availability: Free/Developer/Hobbyist = no SLA. Startup = 99.99% uptime SLA (1 VM). Business = high availability with 2 dedicated VMs and automatic failover. Premium = high availability with 3 VMs including 1 standby node. HA cost of entry is $75/month (Startup plan).
