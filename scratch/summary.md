CAPTURE: Processed 0-raw/2026-11-30-hetzner-cloud.md → sources/2026-11-30-hetzner-cloud.md (428 lines, Hetzner Cloud pricing page)

ATOMS_CREATED:
- 2026-1130-hetzner-one-click-apps.md
  * Claim: Hetzner Cloud offers 12 free one-click apps (Docker, WordPress, Nextcloud, GitLab, Grafana, Jitsi Meet, Owncast, PhotoPrism, Prometheus, RustDesk, WireGuard, WordPress)
  * Sources: sources/2026-11-30-hetzner-cloud.md
  * Links: [[2026-1023-hetzner-cpx02-1-vcpu-5-99-al-mes]], [[2026-1023-hetzner-presupuesto-4-euros-no-alcanza]]
  * Why It Matters: Enables rapid deployment of popular software without initial config, reduces time-to-value; relevant for vault's ≤€4/mes budget constraint
  * Friction: Budget tension — CPX02 default plan (€5.99/mes) is 49% above the vault's €4/mes ceiling, though one-click apps add no extra cost

ATOMS_EXTENDED:
- 2026-1023-hetzner-comparativa-trafico-20tb-contra-hyperscalers.md
  * Added "Nota de extensión 2026-11-30" with latest comparison numbers:
    - AWS €1,599.78/mo, Azure €1,319.59/mo, Google €1,360.09/mo, Hetzner €0.00/mo
    - Average traffic cost savings with Hetzner: €-4,571.89/mes
  * Maintains central observation: the ahorro medio does NOT derive from the three individual differences
  * Preserves firm vault datum: Hetzner €0.00/mo a 20 TB frente a más de €1.280/mes en los tres hyperscalers

FRICTIONS_RAISED:
- 2026-1130-hetzner-one-click-apps.md [FRICTION]: Budget conflict between vault's ≤€4/mes ceiling and CPX02 default plan at €5.99/mes (49% over). The friction notes that one-click apps add no extra cost but the base plan exceeds the budget — requires human judgment whether to accept slightly over-budget for convenience or seek a cheaper entry plan.

ERRORS: None. Both atoms follow house rules format (YAML frontmatter, ## Claim, ## Why It Matters, ## Related Atoms, optional ## [FRICTION]), link ≥2 related atoms via [[wikilink]], and reference real sources in sources/.