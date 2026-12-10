---
id: 2026-12-05-workos-audit-logs-pricing
type: atom
certainty: solid
sources: [sources/2026-12-05-workos-pricing.md]
links: ["[[2026-12-05-workos-pricing]]", "[[2026-1130-workos-audit-logs-pricing]]", "[[2026-1111-workos-audit-logs-pricing]]"]
---
## Claim
WorkOS Audit Logs pricing has **two independent line items**: **SIEM connection streaming: $125 / mo per connection**, and **event retention: $99 / mo per million events stored**. Streaming connects logs to a SIEM destination; retention charges for stored event volume month-over-month.

## Why It Matters
Audit Logs are an RFP-mandated compliance feature for corporate customers. The $125 / mo per SIEM connection means adding Splunk or Datadog as a log destination costs $125 each monthly. The $99 / mo per million events stored creates variable cost based on login activity — high-login applications generate recurring audit costs. For MyOwnClone's tenant cost model, these must appear as separate tenant-level line items (per-SIEM and per-event), not as platform overhead. This atom confirms the same two-independent-lines structure seen in the Nov 2026 atom [[2026-1031-workos-audit-logs-125-por-siem-y-99-por-millon-de-eventos]], with the Dec 2026 capture validating that these lines appear under the "Estimate your costs" calculator section rather than under a labeled "Audit Logs" product header.