---
id: 2026-12-02-clerk-protect-addon
type: atom
certainty: solid
sources: [sources/2026-12-02-clerk-pricing.md]
links: [["2026-12-02-clerk-b2b-auth-addon"], ["2026-12-02-clerk-business-plan"], ["2026-12-02-clerk-hobby-free"]]
---
## Claim

The Protect add-on provides brute force prevention on by default, always free for all plans. Basic protections include CAPTCHA challenges and device checks. Business plan users additionally get advanced protections: rate limits, network-type blocks, and country restrictions. Advanced protections cost 10,000 free per month, then $0.002 per check beyond the free threshold.

## Why It Matters

Built-in fraud protection at no extra cost lowers the security operational burden for all users, from individual developers to enterprises. The free brute force prevention is immediately useful for apps facing automated attack traffic, while the per-check pricing ($0.002) after 10,000 free monthly checks is predictable for moderate-volume workloads and scales linearly with usage. The inclusion of rate limits, network-type blocks, and country restrictions on the Business plan provides defense against sophisticated attacks.

## [FRICTION]

> The 10,000 free advanced protection checks per month may be exceeded by applications with frequent security events, leading to unexpected costs at $0.002 per check beyond the threshold. Rate limits configured without proper tuning may block legitimate traffic during traffic spikes, creating user experience issues. Country restrictions may inadvertently block users from regions with less common IP patterns, requiring careful configuration to avoid excluding legitimate users. The threshold of 10,000 free checks per month may not scale proportionally with organizational size, creating cost uncertainty for growing enterprises.

---