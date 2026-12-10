---
id: 2026-1105-azure-architecture-center-tercer-modo-de-render-cuerpo-completo-sin-navegacion
type: atom
certainty: solid
sources: [sources/2026-11-05-azure-architecture-center.md]
links: ["[[2026-1104-azure-architecture-center-el-render-delgado-omite-get-started-seguridad-y-frameworks]]", "[[2026-1102-azure-architecture-center-tres-capturas-con-contenido-distinto]]", "[[2026-1104-azure-architecture-center-cuarta-captura-identica-a-la-del-11-02]]", "[[2026-1105-azure-architecture-center-get-started-vuelve-con-cuatro-tarjetas-en-url-absoluta]]"]
---

## Claim
La captura del **2026-11-05** introduce un **tercer modo de render** del slug, distinto tanto del "completo con navegación" del 11-01 como del "delgado" del 11-02/11-04: el **cuerpo entero del catálogo vuelve a renderizarse —las 3 secciones (`## Get started`, `## Design areas` con sus **6** áreas incluida "Secure and connect workloads", y `## Frameworks and reference`)— pero sin la navegación del sitio** (sin menús, sin "Sign in", sin footer legal). Medidas: 193 líneas, 6.141 bytes, `word_count: 381`, 41 enlaces markdown (0 relativos), de los cuales 27 son enlaces de contenido a URLs absolutas (incluido el "Read in English" de la tabla de contenidos) y 14 son iconos `media/` (6 únicos).

## Why It Matters
Deja de existir la dicotomía "captura completa (11-01) vs captura reducida (11-02/11-04)" con la que el vault venía trabajando: hay un **estado intermedio** que solo se ve el 11-05, con la misma densidad de contenido del 11-01 pero sin la capa de navegación. La consecuencia operativa es de **diagnóstico de pipeline**: `word_count` y el recuento de enlaces ya no bastan para clasificar una captura de este slug como "con navegación" o "sin navegación" — 381 palabras y 41 enlaces son intermedios entre 272/20 y 1.162/207. Y como ya hay secuencia suficiente del slug, la regla operativa que este átomo impone es: **clasificar por presencia de las 3 secciones y por el recuento de enlaces de contenido, no por el `word_count`**, que solo mide el texto capturado y no su procedencia.

## [FRICTION]
> [[2026-1104-azure-architecture-center-el-render-delgado-omite-get-started-seguridad-y-frameworks]] encuadra el slug con dos estados ("modo completo" del 11-01 vs "modo delgado" del 11-02/11-04) y deja explícito que, si la siguiente captura salía en modo completo, el contraste 11-01 ↔ 11-02/11-04 seguiría siendo el que permite fechar la última versión del catálogo, y que si salía en modo delgado se confirmaría que el render delgado era "el estado estable del slug en esta ventana".
> La captura del **11-05 no sale en ninguno de los dos**: sale en un modo **completo en contenido pero sin navegación**, con lo que el encuadre binario queda incompleto. No es una refutación de lo que el átomo viejo afirma sobre el 11-04 (eso sigue siendo literalmente cierto), pero sí invalida su regla de decisión ("si sale en modo completo… si sale en modo delgado…"), porque la variable real —qué parte del HTML sobrevive al pipeline— produce al menos **tres** resultados observables y no dos.
> La conclusión de fondo del átomo viejo **sí se refuerza**: la ausencia de "Get started", del área de seguridad y de "Frameworks and reference" el 11-04 fue un artefacto de render, no una retirada de contenido, tal como se ve en [[2026-1105-azure-architecture-center-get-started-vuelve-con-cuatro-tarjetas-en-url-absoluta]] y en [[2026-1102-azure-architecture-center-tres-capturas-con-contenido-distinto]].
> Marcado para juicio humano, no auto-resuelto: no se reescribe el átomo viejo; la corrección vive aquí.

## Nota de verificación
`diff sources/2026-11-04-azure-architecture-center.md sources/2026-11-05-azure-architecture-center.md`: el 11-05 **añade** las 3 secciones que el 11-04 no tenía. Recuentos con `grep -o ']('`: 11-05 → 41 (0 relativos, 14 a `media/`), 11-01 → 207, 11-04 → 20. Cabeceras `##`: 11-05 → 3, 11-01 → 3, 11-04 → 1. El 11-05 **no** contiene ni "Sign in", ni "Skip to main content", ni "Your Privacy Choices", ni "© Microsoft 2026" — toda la capa de navegación y pie que sí tenía el 11-01.
Marcador adicional del modo: el 11-05 vuelve a incluir la línea `Table of contents[Read in English](https://learn.microsoft.com/en-us/azure/architecture/)` — presente en el 11-01 y ausente en el 11-02/11-04. El enlace "Read in English" apunta **a la propia URL en inglés de la página** (`/en-us/azure/architecture/`), es decir, es un selector de idioma que en esta captura no ofrece ninguna alternativa visible.
