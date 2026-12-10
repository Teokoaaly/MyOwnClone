---
id: 2026-1105-workos-sexta-captura-con-cuerpo-byte-identico-a-la-del-11-04
type: atom
certainty: solid
sources: [sources/2026-11-05-workos-pricing.md]
links: ["[[2026-1104-workos-precios-estables-en-cinco-capturas]]", "[[2026-1103-workos-calculadora-interactiva-y-cta-schedule-a-call]]", "[[2026-1104-workos-authkit-vuelve-a-publicar-2500-por-millon-adicional]]"]
---

## Claim
La **sexta** captura de `workos.com/pricing` (2026-11-05) tiene el **cuerpo byte a byte idéntico** al de la quinta (2026-11-04): el `diff` de los ficheros de `sources/` devuelve **una sola diferencia de contenido** — el campo `captured:` del frontmatter (línea 3) — más **una línea en blanco insertada** entre el cierre del frontmatter y el primer encabezado, y el **salto de línea final** que el fichero del 11-04 no lleva. Tamaño **9.909 → 9.911 bytes** (+2, exactamente el `\n` de la línea en blanco más el `\n` final), `word_count` declarado **1067 en ambas** (recuento directo `wc -w`: **1077 en ambas**), y el **md5 del cuerpo** coincide en todo salvo el salto final. Ningún precio, nombre de plan, cifra ni frase del cuerpo ha cambiado.

## Why It Matters
Es el átomo de **estabilidad** de la sexta captura y fija la línea base del slug: **la página de precios de WorkOS lleva seis capturas (10-31, 11-01, 11-02, 11-03, 11-04, 11-05) sin una sola variación de contenido**, lo que confirma que la única incertidumbre del modelo de identidad del vault no es el precio sino **qué página lo renderiza** — exactamente el problema metodológico que documentan [[2026-1103-workos-calculadora-interactiva-y-cta-schedule-a-call]] y la forma de este átomo.

La consecuencia práctica es una mejora de citabilidad: como el cuerpo del 11-05 es indistinguible del del 11-04, **cualquier afirmación del vault que cite "la captura del 11-04" puede citar indistintamente la del 11-05**, y el pipeline puede usar el 11-05 como confirmación de segunda fuente de todo lo que el volcado crudo del 11-04 aportó (la fila de AuthKit con **$2,500 / mo**, el bloque "### Audit Logs" con sus dos deslizadores, la escala de niveles de soporte "## Support SLAs"). Los precios del corpus WorkOS quedan así corroborados por **seis** capturas, no por cinco, tal como se registra en [[2026-1104-workos-precios-estables-en-cinco-capturas]] y [[2026-1104-workos-authkit-vuelve-a-publicar-2500-por-millon-adicional]].

Nota metodológica: el `word_count` del frontmatter (1067) **no coincide** con el recuento real de palabras del fichero (1077); como el valor declarado es idéntico en ambas capturas, sirve como señal de "no ha entrado texto nuevo", pero no como medida de palabras del documento.

## Nota de verificación
`diff sources/2026-11-04-workos-pricing.md sources/2026-11-05-workos-pricing.md` → sólo tres diferencias: `captured: 2026-11-04` → `captured: 2026-11-05` (línea 3); inserción de una línea vacía en la 7; y "\ No newline at end of file" en la última línea del 11-04, ausente en el 11-05. Comparación de cuerpos (`tail -n +7` del 11-04 frente a `tail -n +8` del 11-05) → idénticos salvo el salto de línea final. md5 de fichero completo: 11-04 `1c86e7aba5904626360c7d08abfa59fa`, 11-05 `e63a05e558134343b9de6903efb23a13`. `wc -c`: 9.909 → 9.911. `wc -lw`: 612/1.077 → 614/1.077.
