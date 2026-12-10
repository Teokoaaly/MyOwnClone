---
id: 2026-1105-azure-architecture-center-get-started-vuelve-con-cuatro-tarjetas-en-url-absoluta
type: atom
certainty: solid
sources: [sources/2026-11-05-azure-architecture-center.md]
links: ["[[2026-1101-azure-architecture-center-cuatro-puntos-de-entrada]]", "[[2026-1104-azure-architecture-center-el-render-delgado-omite-get-started-seguridad-y-frameworks]]", "[[2026-1105-azure-architecture-center-tercer-modo-de-render-cuerpo-completo-sin-navegacion]]", "[[2026-1105-azure-architecture-center-las-urls-vuelven-a-ser-absolutas-y-el-11-04-era-una-excepcion]]"]
---

## Claim
La sección **"Get started"** vuelve a renderizarse en la captura del **2026-11-05** (no estaba ni en el 11-02 ni en el 11-04) con sus **cuatro** tarjetas y sus cuatro destinos en **URL absoluta**: *Browse architectures* (`/azure/architecture/browse/`, "Explore reference architectures, example workloads, and solution ideas."), *Learn the fundamentals* (`/azure/architecture/guide/`, "Understand architecture styles, design principles, and best practices."), *Make technology choices* (`/azure/architecture/guide/technology-choices/technology-choices-overview`, "Compare and select the right Azure services for your workload.") y *Apply design patterns* (`/azure/architecture/patterns/`, "Use proven patterns to solve common cloud design challenges."). El texto introductorio es "Choose a starting point based on what you need to do."

## Why It Matters
Confirma que la sección **no fue retirada** del sitio: es la cuarta vez que el vault la ve, y ahora con el formato de tarjeta en líneas separadas (icono → enlace → descripción) en lugar de la lista inline `* ![Image N](…) [título](…)` del 11-01 — el mismo contenido con otra maquetación del extractor. La consecuencia práctica para el vault es de **trazabilidad de citas**: a partir del 11-05, los cuatro puntos de entrada del center son citables desde **dos** capturas (11-01 y 11-05) y no solo desde una, y sus destinos pueden citarse como **URL completa** — lo que cierra el problema de forma de href que arrastraba el modo delgado (ver [[2026-1101-azure-architecture-center-cuatro-puntos-de-entrada]] y [[2026-1104-azure-architecture-center-el-render-delgado-omite-get-started-seguridad-y-frameworks]]). Nota de método: la tabla de deltas del orquestador para este slug mencionaba **dos** tarjetas ("Browse architectures" y "Learn the fundamentals"); el fichero capturado contiene **cuatro** — la tabla está incompleta, no el HTML.

## Nota de verificación
`sources/2026-11-05-azure-architecture-center.md`, líneas 14-56: `## Get started` con las 4 tarjetas y sus 4 URLs absolutas bajo `https://learn.microsoft.com/en-us/azure/architecture/`. Comparación con `sources/2026-11-01-azure-architecture-center.md` (líneas 268-279): mismas 4 entradas y mismos destinos, distinto formato de viñeta. `grep -c 'Get started'` en las cinco capturas: 10-31 → 0, 11-01 → 1, 11-02 → 0, 11-04 → 0, 11-05 → 1.
