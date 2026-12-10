---
id: 2026-12-05-clerk-connection-faq-contradiction
type: atom
certainty: solid
sources: [sources/2026-12-05-clerk-pricing.md]
links: [[2026-1129-clerk-conexiones-faq-frente-a-tabla], [2026-12-02-clerk-pro-plan]]
---
## Claim

The Clerk pricing FAQ states "Pro is $20/mo billed annually and includes 1 Enterprise connection" while the "Full price breakdown" table states "SSO connections: 1 connection included per app" and "Directory Sync connections: 1 connection included per app". This contradiction between FAQ and table persists in the 2026-12-05 capture, marking the sixth consecutive capture where the discrepancy has appeared without resolution. The FAQ references "Enterprise connection" as a single concept, while the table lists two distinct connection types (SSO and Directory Sync) with separate inclusion counts.

## Why It Matters

Users relying on the FAQ for feature inclusion decisions may incorrectly assume one Enterprise connection covers both SSO and Directory Sync, or conversely may overpay for additional connections they believe are included. The ambiguity affects architecture decisions around multi-tenant isolation, identity provider setup, and user provisioning workflows. Since the contradiction has persisted across six captures, it is structurally unresolved and requires explicit vendor clarification.

## [FRICTION]

> This contradiction has persisted across six consecutive captures (2026-11-04 through 2026-12-05), indicating a structural misalignment between Clerk's pricing table and FAQ. The FAQ mentions "1 Enterprise connection included" in the Pro plan section, while the table includes "1 SSO connection included per app" and "1 Directory Sync connection included per app" as separate line items. Both cannot be fully correct in their Conteo. This friction is marked for human judgment, not auto-resolution, as the discrepancy persists without correction across multiple capture cycles.

> — The FAQ references "Enterprise connection" as a unified concept, while the table counts SSO and Directory Sync as separate connection types with independent inclusion limits. Neither source clarifies whether the "Enterprise connection" from the FAQ subsumes both table-listed types or represents a distinct third category.

---