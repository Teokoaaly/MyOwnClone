# Auth0 Pricing and Security Features

*Last updated: 2026-11-30*

## Overview
Auth0 provides identity management and authentication platform with pricing tiers that separate core authentication features from advanced security capabilities. The platform offers a free plan and multiple paid tiers, with features progressively unlocked across tiers. A consistent friction pattern emerges where entry-level plans have restrictions that are not clearly documented, pushing users toward higher-priced tiers for features that should be baseline.

## Key Ideas
- **Free plan**: Core authentication functionality without MFA, adaptive risk-based authentication, or fine-grained authorization
- **Adaptive MFA**: Triggers MFA only when login is suspected to be risky via risk profiles, rather than requiring MFA at every authentication; improves security usability by reducing friction for legitimate users
- **Fine-grained authorization**: Fine-grained authz controls for managing permissions at a granular level; available on higher tiers
- **Attack protection**: Detects and blocks malicious authentication attempts; available on higher tiers
- **M2M tokens**: Machine-to-machine token management for server-to-server authentication; available on higher tiers
- **HIPAA/PCI compliance**: Specialized compliance certifications for healthcare and payment card industry; available on enterprise tier
- **Private cloud**: On-premises deployment option for data residency and security requirements; available on enterprise tier
- **Risk profiles**: Multiple risk levels (low, medium, high) that determine when Adaptive MFA is triggered; configuration and calibration of risk thresholds is a common setup friction

## Tier Disparities and Frictions
- **Adaptive MFA on base plans**: Adaptive MFA protection against malicious attacks with minimal user impact is not available on lower tiers, forcing users to upgrade for risk-based authentication
- **Fine-grained vs. attack protection**: Fine-grained authz and attack protection are separate features on separate tiers, creating a scenario where users may have fine-grained control but lack malicious attempt detection, or vice versa
- **M2M token limitations**: Machine-to-machine token management availability varies by tier, with advanced features like expiration policies and scopes restricted to higher plans
- **Compliance certifications**: HIPAA and PCI compliance are enterprise-only, creating a barrier for healthcare/fintech startups on lower budgets
- **Private cloud latency**: On-premises deployment resolves data residency but may introduce latency compared to cloud-native deployment, especially for globally distributed users

## Open Questions
- Verify whether the Adaptive MFA risk-triggering behavior is configurable per-risk-profile or if there is a global threshold that applies across all authentications
- Track if the fine-grained authorization model can express the same permission patterns as the coarser role-based model, or if some patterns require the higher-tier feature set
- Determine if the Attack Protection feature includes real-time blocking or if there is a detection-to-blocking latency that affects user experience
- Assess whether the M2M token scope limitations are a technical constraint or a deliberate tier-separation strategy
- Evaluate if the latency introduced by Private Cloud deployment is measurable and significant for typical auth latency requirements (sub-100ms)