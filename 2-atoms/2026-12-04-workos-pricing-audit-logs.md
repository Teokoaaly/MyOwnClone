---
id: 2026-12-04-workos-pricing-audit-logs
type: atom
certainty: solid
sources: [sources/2026-12-04-workos-pricing.md]
links: ["[[2026-12-04-workos-pricing]]", "[[2026-1031-workos-audit-logs-125-por-siem-y-99-por-millon-de-eventos]]"]
---
## Claim
WorkOS Audit Logs pricing has two independent lines: **SIEM connection streaming: $125 / mo per connection**, **event retention: $99 / mo per million events stored**. Streaming connects logs to a SIEM destination; retention charges for stored event volume month-over-month.

## Why It Matters
Audit Logs are an RFP-mandated compliance feature for corporate customers. The $125 / mo per SIEM connection means adding Splunk or Datadog as a log destination costs $125 each monthly. The $99 / mo per million events stored creates variable cost based on login activity — high-login applications generate recurring audit costs. For MyOwnClone's tenant cost model, these must appear as separate tenant-level line items (per-SIEM and per-event), not as platform overhead.

## [FRICTION]
> The Nov 2026 atom [[2026-1031-workos-audit-logs-125-por-siem-y-99-por-millon-de-eventos]] confirms the same two independent pricing lines with identical rates ($125 / mo per SIEM connection, $99 / mo per million events stored). The Dec 2026 capture validates that these lines appear under the "Estimate your costs" calculator section, not under a labeled "Audit Logs" product header — the page presents streaming and retention as independent cost items alongside Custom Domain, SSO, and Directory Sync, rather than as a bundled Audit Logs product. Both readings are consistent: the pricing structure is the same, only the page's organizational grouping differs.