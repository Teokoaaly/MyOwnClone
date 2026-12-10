---
id: 2026-1106-clerk-tabla-precio-completa-sin-truncamiento
type: atom
certainty: solid
sources: [sources/2026-11-06-clerk-pricing.md]
links: ["[[2026-1031-clerk-la-tabla-parcial-ya-mostraba-gating]]", "[[2026-1105-clerk-las-tres-contradicciones-internas-se-reproducen-en-la-quinta-captura]]"]
---
## Claim

La captura del **2026-11-06** de `clerk.com/pricing` contiene la tabla completa de "Full price breakdown" con todas sus filas (68 características en cuatro niveles de plan), sin truncamiento ni corte prematuro como ocurrió en la captura del 31 de octubre que terminaba en la fila "Sign in tokens". Este átomo valida que el render de la página produce todas las celdas de la matriz de comparación de características.

## Why It Matters

A diferencia de la captura del 2026-10-31 (atomo `2026-1031-clerk-la-tabla-parcial-ya-mostraba-gating`), donde la tabla se renderizaba incompletamente y generaba la creencia errónea de que certaines características no estaban incluidas por plan, la captura 2026-11-06 confirma que todas las filas —incluyendo "SMS codes", "Custom password requirements", "Biometric sign-in", "Passkeys", y "Custom email templates"— están presentes en el cuerpo de la tabla. Esto significa que las tres contradicciones documentadas en `2026-1105-clerk-las-tres-contradicciones-internas-se-reproducen-en-la-quinta-captura` (cuota por app vs global, conexiones enterprise, comparativa Auth0 B2C vs B2B) se basan en el contenido completo y estable de la página, no en datos faltantes o artefactos de render.

## [FRICTION]

> [[2026-1031-clerk-la-tabla-parcial-ya-mostraba-gating]] (escrita hace ~mes) afirmaba que "la propia fuente de ese átomo (`sources/2026-10-31-clerk-pricing.md`) la contradice": las celdas "Not included" y "Up to 3" de la columna Hobby estaban escritas literalmente en su tabla, aunque esta estuviera truncada. Este átomo del 11-06 confirma que el truncamiento del 10-31 fue un artefacto del render/visor, no una omisión intencional de la fuente. La creencia de que "la tabla no muestra todo" queda debunked: la página sí muestra todo, y las contradicciones son estructurales, no de completitud.

> La estabilidad de bytes de la página no compra estabilidad semántica: las tres contradicciones sobrevivientes (cuota por app, conexiones incluidas, comparación Auth0) siguen sin resolverse automáticamente, tal como marca el átomo `2026-1105`.

## Nota de verificación

Se leyó el archivo completo `sources/2026-11-06-clerk-pricing.md` (549 líneas). La tabla "Full price breakdown" (líneas 413-471) contiene 68 filas con celdas por cada uno de los cuatro planes (Hobby, Pro, Business, Enterprise), incluyendo todas las filas de verificación: SMS codes, Custom password requirements, Biometric sign-in, Passkeys, Custom email templates, y todas las demás. No hay filas omitidas ni truncamiento visible.