---
id: 2026-11-30-r2-workers-native-mc
type: atom
certainty: solid
sources: [sources/2026-11-30-cloudflare-r2-pricing.md]
links: ["[[2026-11-30-r2-sin-egress-mc]]", "\"[[2026-11-30-r2-api-s3-compatible-mc]]\""]
---

## Claim
R2 integrates natively with Cloudflare Workers, allowing direct bucket access from Workers code without managing API keys or SDKs.

## Why It Matters
Developers can read and write objects from Worker code using a native API, eliminating the operational overhead of separate authentication, SDK installation, and network overhead. This enables stateful applications that read/write data globally with minimal setup.

---