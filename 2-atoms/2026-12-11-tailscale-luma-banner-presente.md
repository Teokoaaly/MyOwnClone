---
id: 2026-12-11-tailscale-luma-banner-presente
type: atom
certainty: solid
sources: [sources/2026-12-11-tailscale-kb.md]
links: ["[[2026-1105-tailscale-primera-promo-de-evento-en-seattle-con-aws]]", "[[2026-12-13-tailscale-docs-structure]]"]
---
## Claim
The Tailscale KB documentation capture from 2026-12-11 includes a Luma event promotion banner at the top of the file, advertising \"Come build with Tailscale & AWS in Seattle\" with a save-your-spot call to action, indicating marketing content from an external platform is being captured alongside the technical documentation.

## Why It Matters
The presence of third-party marketing banners (Luma/Seattle event) in the KB index capture represents contaminant data that mixes promotional material with technical documentation. This has practical consequences for the vault's retrieval systems: users searching for Tailscale technical information may encounter event promotion text, and the corpus cannot distinguish between internally-produced documentation content and externally-sourced marketing material without explicit tracking of banner appearances.

## [FRICTION]
> [[2026-1105-tailscale-primera-promo-de-evento-en-seattle-con-aws]] this banner first appeared in the 2026-11-05 capture as the \"primera\" (first) occurrence, with the same Luma URL structure. The 2026-12-11 capture confirms the banner persists across multiple months, establishing it as a recurring contaminant rather than a one-time fetch anomaly. Both captures show the same rendering issue where \"SeattleSave\" appears without a space, suggesting the fetcher's text extraction has a consistent bug when handling this external link. This pattern means the vault must treat any Tailscale KB index capture as potentially containing non-technical content, and researchers must filter for banner presence when using the corpus for analysis.
