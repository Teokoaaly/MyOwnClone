---
id: 2026-11-11-clerk-api-keys-m2m-tokens
type: atom
certainty: solid
sources: [raw/articles/2026-11-11-clerk-pricing.md]
links: []
---
## Claim
API Keys & M2M Tokens are available across all plans: Hobby has a limit per month (number unspecified), Pro includes 1,000 creations and 100,000 verifications per month with overage at $0.001 each, and Business/Enterprise include the same quotas with overage at $0.00001 per verification — M2M Token creation and verification quotas mirror API Key quotas identically across plans.

## Why It Matters
The drastic difference in verification overage rates ($0.001 vs $0.00001) between Pro and Business/Enterprise means high-volume machine-to-machine workloads achieve significant cost savings by upgrading to Business, but the unspecified Hobby limit creates uncertainty for free-tier M2M automation.

## [FRICTION]
> The Hobby plan lists \"API Keys & M2M Tokens\" with \"limit per month\" but does not specify the quota number, while Pro offers 1,000 creations and 100,000 verifications — it is unclear whether Hobby's limit is lower, equal, or higher than Pro's published quotas, creating ambiguity for developers building free-tier automated workflows.