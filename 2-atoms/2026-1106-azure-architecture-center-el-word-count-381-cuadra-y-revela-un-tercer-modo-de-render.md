---
id: 2026-1106-azure-architecture-center-el-word-count-381-cuadra-y-revela-un-tercer-modo-de-render
type: atom
certainty: solid
sources: [sources/2026-11-06-azure-architecture.md]
links: ["[[2026-1104-azure-architecture-center-el-word-count-si-cuadra-con-el-cuerpo-capturado]]", "[[2026-1105-azure-architecture-center-el-word-count-381-cuadra-y-revela-un-tercer-modo-de-render]]", "[[2026-1102-azure-architecture-center-tres-capturas-con-contenido-distinto]]"]
---

## Claim

El `word_count` del **2026-11-06** sigue cuadrando exactamente con el cuerpo capturado: declara **381** y `tail -n +7 | wc -w` devuelve **381**. Es la **quinta** captura del slug en que el metadato coincide (11-01 → 1.162, 11-02 → 272, 11-04 → 272, 11-05 → 381, 11-06 → 381; solo el 10-31 declaraba 1.123 frente a 238 reales). Pero 381 introduce un valor que **no encaja en la escala binaria** que el vault venía usando: el 11-06 contiene **más** contenido que el 11-04 (41 enlaces frente a 20, 3 secciones frente a 1) y **menos palabras** que el 11-01 (381 frente a 1.162), porque le falta la navegación y el pie del sitio.

## Why It Matters

Convierte el `word_count` en un **medidor de texto capturado, no de contenido del catálogo**, y con un valor que abre una tercera escala: 272 / 381 / 1.162 no son \"poco / mucho / todo\" sino tres modos de render distintos (ver [[2026-1105-azure-architecture-center-tercer-modo-de-render-cuerpo-completo-sin-navegacion]]). La regla operativa para el vault: **el `word_count` no permite comparar el tamaño del catálogo entre capturas de este slug**; hay que apoyarse en el recuento de enlaces de contenido y en la presencia de las secciones. Es también la quinta confirmación de que el metadato es fiel (ver [[2026-1104-azure-architecture-center-el-word-count-si-cuadra-con-el-cuerpo-capturado]]), lo que refuerza la regla ya establecida en [[2026-1102-azure-architecture-center-tres-capturas-con-contenido-distinto]] de citar siempre la captura concreta.

## Nota de verificación

`tail -n +7 sources/2026-11-06-azure-architecture.md | wc -w` → 381, igual al `word_count: 381` del frontmatter. Enlaces markdown (`grep -o ']('`): 11-01 → 207, 11-04 → 20, 11-05 → 41, 11-06 → 41. Secciones `##`: 11-01 → 3, 11-04 → 1, 11-05 → 3, 11-06 → 3.