---
id: 2026-1105-workos-la-etiqueta-available-for-all-accounts-sigue-descolocada-en-la-sexta-captura
type: atom
certainty: solid
sources: [sources/2026-11-05-workos-pricing.md]
links: ["[[2026-1104-workos-la-etiqueta-available-for-all-accounts-se-descoloca]]", "[[2026-1103-workos-inventario-de-funciones-de-authkit]]", "[[2026-1105-workos-sexta-captura-con-cuerpo-byte-identico-a-la-del-11-04]]"]
---

## Claim
La captura del **2026-11-05** de `workos.com/pricing` vuelve a colocar la etiqueta **"Available for all accounts"** **descolocada** de la lista de funciones, exactamente igual que la del 11-04: la etiqueta está en la **línea 506**, en el tramo del banner enterprise (después de "Powered by WorkOS" y del logo de Clay, línea 504) y **antes** del encabezado "## Batteries included" (línea 508). Ninguna de las diez funciones de AuthKit (Social Auth, Email + Password, Magic Auth, MFA, Email verification, Organization auth policies, JIT provisioning, Passkeys, RBAC, CLI Authentication) lleva marca de disponibilidad. La secuencia queda así: 10-31 **no la trae en ninguna parte**; 11-03 **adherida a "Social Auth"**; 11-04 **descolocada**; 11-05 **descolocada**.

## Why It Matters
El dato nuevo no es que la etiqueta se descoloque, sino que **el descolocamiento se repite en dos capturas consecutivas**. Esto cambia la lectura de [[2026-1104-workos-la-etiqueta-available-for-all-accounts-se-descoloca]]: si el extractor simplemente reordenara el DOM de forma aleatoria, es improbable que dos capturas consecutivas produzcan exactamente la misma posición (con un desplazamiento de una línea, que solo refleja la línea en blanco añadida en el frontmatter del 11-05). La hipótesis más económica pasa a ser: **el 11-03 fue el render anómalo y el estado habitual de la página es la etiqueta flotante** —es decir, la lectura de [[2026-1103-workos-inventario-de-funciones-de-authkit]] ("el único ítem con marca explícita de disponibilidad es 'Social Auth — Available for all accounts'") fue un artefacto de esa captura, no una propiedad estable.

Operativamente, la conclusión del vault se refuerza y se acota: **la página incluye en algún punto la etiqueta "Available for all accounts", pero no es atribuible con seguridad a ninguna función concreta**, y ninguna función de AuthKit tiene línea de precio propia (la única que las monetiza es el MAU, ver [[2026-1105-workos-sexta-captura-con-cuerpo-byte-identico-a-la-del-11-04]]). Es la lección de higiene de fuente aplicada por segunda vez: no colgar una afirmación sobre la granularidad de un badge comercial de una posición que el extractor mueve entre capturas.

## [FRICTION]
> [[2026-1103-workos-inventario-de-funciones-de-authkit]] afirma en su nota de verificación que "el único ítem con marca explícita de disponibilidad es 'Social Auth — Available for all accounts'; los restantes se listan sin indicación de plan ni de precio".
> Este átomo presiona esa creencia en un punto concreto, ahora con **dos capturas consecutivas** de respaldo: en la del **11-04** y en la del **11-05** la etiqueta **no está adherida a Social Auth** sino flotando en las líneas 505 y 506 respectivamente, antes de "Batteries included", y ninguna función aparece marcada.
> Ambas no pueden ser simultáneamente correctas: o la etiqueta pertenece estructuralmente a Social Auth (y el extractor la descoló en dos renders consecutivos, lo que es improbable) o pertenece a la sección "Batteries included" en su conjunto (y entonces el 11-03 la asoció por error al ítem contiguo). Marcado para juicio humano, no auto-resuelto. **Ninguna de las dos lecturas altera precios ni la lista de funciones**, que es lo que el átomo sostiene.

## Nota de verificación
sources/2026-11-05-workos-pricing.md: "Powered by WorkOS" (502), imagen clay-logo-dark (504), "Available for all accounts" (506), "## Batteries included" (508), y "### Social Auth / Authentication with Microsoft, Google, and more" (512-514) sin etiqueta. Fuentes del 11-04: 501 / 503 / 505 / 507. Verificado con `grep -n 'Available for all accounts'` sobre la fuente del 11-05: una única coincidencia, línea 506.
