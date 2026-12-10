---
id: 2026-1105-tailscale-el-badge-de-validacion-gana-copy-as-markdown-y-el-enlace-docs-md
type: atom
certainty: solid
sources: [sources/2026-11-05-tailscale-docs.md]
links: ["[[2026-1104-tailscale-quinta-captura-sin-cifras-de-precio-ni-plan]]", "[[2026-1104-tailscale-el-metadato-word-count-de-las-capturas-no-es-confiable]]", "[[2026-1101-tailscale-kb-captura-26-lineas-utiles-y-340-de-navegacion-duplicada]]"]
---

## Claim
El badge de validación de `tailscale.com/kb` cambia de formato por primera vez en el corpus: de la línea plana **"Last validated Feb 4, 2026"** (11-02 y 11-04) a **"Last validated: Feb 4, 2026\|Copy as Markdown\| [View as Markdown](https://tailscale.com/docs.md)"** (11-05). La fecha no cambia — sigue siendo **Feb 4, 2026**, la misma en todas las capturas — pero el badge incorpora ahora dos artefactos nuevos: una acción **"Copy as Markdown"** y un **enlace a `https://tailscale.com/docs.md`**, una variante `.md` del propio índice. La captura del 11-01 (el render completo de 630 líneas) ya contenía esa misma línea de badge en su bloque de navegación (línea 553), lo que sugiere que el formato no es una novedad del 11-05 sino del **render que recoge la navegación**, que el 11-05 reproduce en forma resumida.

## Why It Matters
Aporta una **fuente nueva y no capturada hasta ahora**: `https://tailscale.com/docs.md` es la misma página de índice entregada como markdown plano por el propio proveedor, es decir, un modo de obtener el mapa de la documentación sin pelearse con el render del fetcher. Eso reduce el valor de seguir recapturando el índice a mano y abre una vía mejor para el backlog de páginas (que [[2026-1101-tailscale-kb-captura-26-lineas-utiles-y-340-de-navegacion-duplicada]] declaraba pendiente): si el `.md` se puede capturar directo, es el candidato natural para fijar el corpus del índice. Y da un criterio de datación verificable: el proveedor declara que **su documentación fue validada por última vez el 4 de febrero de 2026** — una fecha de caducidad real para todo lo que el vault sabe de Tailscale, y anterior a todas las capturas (la primera del corpus es del 2026-10-31). Sobre el método de medición: el `word_count` declarado (358) y el recuento real del cuerpo (359) difieren en uno, coherente con lo observado en los renders ligera (11-04: 316 declarado / 317 real) y en contraposición con los renders con navegación, donde el contador se infla — extremo que [[2026-1104-tailscale-el-metadato-word-count-de-las-capturas-no-es-confiable]] ya dejó medido.

## [FRICTION]
> [[2026-1104-tailscale-quinta-captura-sin-cifras-de-precio-ni-plan]] afirma que "La fecha de validación sigue siendo **'Last validated Feb 4, 2026'**, idéntica en las cinco capturas", tratando el badge como una cadena fija.
> Este átomo presiona esa creencia porque el 11-05 rompe la cadena exacta: la fecha sigue siendo Feb 4, 2026, pero el badge ya no es "Last validated Feb 4, 2026" sino "Last validated: Feb 4, 2026\|Copy as Markdown\| [View as Markdown](https://tailscale.com/docs.md)". Un grep por la cadena literal del badge fallaría en esta captura.
> Ambas no pueden ser simultáneamente la descripción del corpus: o el badge es un bloque estable con variantes de render equivalentes (y entonces "idéntica en las cinco capturas" era una generalización prematura), o el proveedor está cambiando la firma del badge, lo que sería una señal de movimiento en la propia página y no solo en el fetcher.
> Marcado para juicio humano, no auto-resuelto.
