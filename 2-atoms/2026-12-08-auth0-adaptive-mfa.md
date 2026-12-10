---
id: 2026-12-08-auth0-adaptive-mfa
type: atom
certainty: solid
sources: [sources/2026-12-08-auth0-pricing.md]
links: ["[[2026-12-08-auth0-attack-protection]]", "[[2026-12-08-auth0-m2m-tokens]]"]
---

## Claim

Auth0 Adaptive MFA protects against malicious attacks with minimal impact to users. It is designed to only be triggered when a login is suspected to be risky via different risk profiles, reducing friction for legitimate users while maintaining security for high-risk scenarios.

## Why It Matters

Traditional MFA requires every user to authenticate every time, creating unnecessary friction for low-risk logins. Adaptive MFA uses risk analysis to determine when MFA is actually needed, triggering only when the login pattern deviates from the user's normal behavior. This improves the user experience for routine access while maintaining strong security for suspicious logins — particularly valuable for organizations with high daily login volumes where blanket MFA would cause significant productivity loss.

## [FRICTION]

> None identified. Adaptive MFA is a complementary feature that does not contradict existing atoms. However, Adaptive MFA is listed as a separate section on the pricing page, while "Pro Multi-Factor Authentication" is included in the Essentials plan (mentioned in [[2026-12-08-auth0-essentials-plan]]) and "Enterprise Multi-Factor Authentication" in Professional. The relationship between Adaptive MFA and the MFA tiers is not explicitly clarified: is Adaptive MFA a replacement, an enhancement, or a different mode of the same capability? Users may be uncertain whether upgrading to Essentials/Professional gives them Adaptive MFA or the traditional always-on MFA experience.