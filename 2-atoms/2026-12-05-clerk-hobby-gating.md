---
id: 2026-12-05-clerk-hobby-gating
type: atom
certainty: solid
sources: [sources/2026-12-05-clerk-pricing.md]
links: [[2026-1031-clerk-la-tabla-parcial-ya-mostraba-gating], [2026-12-02-clerk-pro-plan]]
---
## Claim

The Hobby plan exhibits explicit feature gating against the "Clerk includes all features across all tiers" belief, with the "Full price breakdown" table showing: Remove Clerk branding is "Not included" for Hobby, Social connections are "Up to 3" (not unlimited), SMS codes carry per-SMS fees ("Not included" for Hobby), and Base price is "$0" (free). The table's Hobby column explicitly marks several features as unavailable or limited, contradicting the impression that all plans include the same feature set.

## Why It Matters

Teams evaluating Clerk for side projects, prototypes, or early-stage startups must understand that the free tier intentionally omits several authentication and user management features. Building on Hobby and later migrating requires reworking user onboarding, branding, and social sign-in configuration. The gating is structural, not accidental, and affects the total cost of ownership when factoring in third-party services to replace the missing Clerk features.

## [FRICTION]

> The atom [[2026-1031-clerk-la-tabla-parcial-ya-mostraba-gating]] previously documented that the 2026-10-31 capture already showed this gating, but the belief "Clerk includes all features across all tiers" persisted among users who read only the feature highlight cards ("+ most authentication features") and skipped the "Full price breakdown" table. This 2026-12-05 capture confirms the gating remains explicitly in the table, indicating the belief endures despite contrary evidence in the source.

---