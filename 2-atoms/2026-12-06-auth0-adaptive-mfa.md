---
id: 2026-12-06-auth0-adaptive-mfa
type: atom
certainty: solid
sources: [0-raw/archive/2026-12-06-auth0-com-f3a35e92f884597b-cache.md]
links: ["[[2026-12-06-auth0-add-ons]]", "[[2026-12-06-auth0-fine-grained-auth]]"]
---

## Claim
Auth0 Adaptive MFA is designed to only be triggered when a login is suspected to be risky via different risk profiles, protecting against malicious attacks with minimal impact to users by adding friction only when necessary.

## Why It Matters
Adaptive MFA balances security and user experience by reducing unnecessary MFA challenges. Instead of requiring MFA on every login, it assesses risk based on factors like location, device, behavior, and signals from third-party threat intelligence, only prompting for second-factor authentication when the risk score exceeds a threshold. This improves login conversion rates while maintaining security.

## [FRICTION]
> [[2026-12-06-auth0-fine-grained-auth]] may conflict with Adaptive MFA configurations for certain risk profiles, as fine-grained authz decisions could override or conflict with risk-based MFA triggering, requiring careful coordination between authorization and authentication layers.
