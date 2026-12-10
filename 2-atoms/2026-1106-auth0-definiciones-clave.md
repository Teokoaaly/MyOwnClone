---
id: 2026-1106-auth0-definiciones-clave
type: atom
certainty: solid
sources: [sources/2026-11-06-auth0-pricing.md]
links: ["[[2026-1101-auth0-plan-free-25000-mau-sin-tarjeta]]", "[[2026-1103-auth0-organizaciones-5-en-free-y-10-en-essentials]]"]
---

## Claim
El render reducido del 2026-11-06 incluye una sección **"Key Definitions"** que define tres conceptos fundamentales: **Monthly Active Users (MAUs)** — defined as any non-internal (non-employee) user that authenticated during a given month for a given tenant; **Organizations** — representing business customers and partners in Auth0 and managing their membership; and **Enterprise Connections** — Enterprise IdPs supporting protocols like AD, LDAP, or SAML to authenticate users. Esta sección aparece solo en el render reducido 11-06 y no en los renders completos anteriores.

## Why It Matters
La sección "Key Definitions" brinda claridad oficial sobre el vocabulario que el vault ya usa en múltiples átomos, pero con una definición autorizada directamente de la página de Auth0. Esto tiene consecuencias prácticas: **cualquier átomo que cite estos términos ahora tiene una fuente primaria explícita** en la página de pricing, lo que refuerza la certeza de claims sobre límites de MAU ([[2026-1101-auth0-plan-free-25000-mau-sin-tarjeta]]), recuento de organizations ([[2026-1103-auth0-organizaciones-5-en-free-y-10-en-essentials]]) y conexiones enterprise. La definición de MAU como "non-internal (non-employee)" también aclara el alcance de las mediciones de uso en los feature matrices y tablas de pricing, resolviendo ambigüedades previas sobre si los empleados conteaban o no.

## [FRICTION]
> Ninguna fricción directa con átomos existentes, ya que esta definición **complementa y aclara** claims previos en lugar de contradirlos. Sin embargo, este átomo revela que definitions previas en el vault sobre MAU y Organizations no tienen una fuente citada en `sources/` — solo referencias entre átomos. La regla operativa que surge: **a partir de ahora, cualquier átomo que use los términos MAU, Organizations o Enterprise Connections debe enlazar a [[2026-1106-auth0-definiciones-clave]] como definición autorizada**, a menos que ya tenga una fuente primaria mejor.