---
id: 2026-1105-el-word-count-no-cambia-pero-los-bytes-suman-dos
type: atom
certainty: solid
sources: [sources/2026-11-05-digitalocean-droplets-pricing.md]
links: ["[[2026-1104-azure-architecture-center-el-word-count-si-cuadra-con-el-cuerpo-capturado]]", "[[2026-1105-digitalocean-precios-identicos-en-las-seis-capturas-del-31-oct-al-5-nov]]", "[[2026-1104-digitalocean-captura-vuelve-a-render-completo-tras-el-render-reducido-del-3-nov]]"]
---

## Claim
El `word_count` declarado en el frontmatter de la captura del **2026-11-05** es **3298, exactamente el mismo valor que declara la del 11-04**, aunque el fichero **crece en 2 bytes** (27.622 → 27.624) y en 2 líneas (350 → 352). Los dos bytes de diferencia tienen un origen único y verificable: el 11-05 inserta **una línea en blanco** entre el cierre del frontmatter (`---`) y el primer encabezado, y **añade un salto de línea final** al fichero (el 11-04 termina en "Cookie Preferences" sin newline; el 11-05, con newline). Ni la línea en blanco ni el salto de línea final **aportan ni una palabra**, de ahí que el `word_count` no se mueva. El cuerpo capturado, medido como `tail -n +8 | wc -w` en el 11-05 y `tail -n +7 | wc -w` en el 11-04, da **3298 palabras en ambos**.

## Why It Matters
Este es el tipo de delta que un pipeline que compara ficheros "a ojo" puede leer como **"algo cambió"** y que en realidad no es contenido: **+2 bytes, +2 líneas, 0 palabras, 0 caracteres de texto**. Sirve como recordatorio operativo del vault: **el frontmatter `word_count` es la señal barata y fiable** para decidir si una captura trajo texto nuevo (y por tanto si hay algo que atomizar), mientras que el tamaño en bytes y el número de líneas quedan contaminados por detalles de formato que el extractor produce de forma no determinista. El mismo criterio ya está calibrado en el slug de Azure, donde se vio que el `word_count` declarado coincidía exactamente con las palabras del cuerpo y que solo fallaba en una captura sin enlaces ([[2026-1104-azure-architecture-center-el-word-count-si-cuadra-con-el-cuerpo-capturado]]); aquí el resultado es aún más limpio, porque **el `word_count` coincide con el cuerpo en las dos capturas y no hay ni una palabra de diferencia entre ellas**.

La conclusión operativa para el slug `digitalocean-droplets-pricing`: la sexta captura **no aporta ni una palabra nueva de texto** sobre la quinta. Todo lo que cambia es el deploy de los assets (ver el átomo hermano del hash de imagen) y dos bytes de formato. Es la base técnica, no la conclusión, de que este turno produce un átomo de estabilidad y no átomos de novedad ([[2026-1105-digitalocean-precios-identicos-en-las-seis-capturas-del-31-oct-al-5-nov]]).

## [FRICTION]
> [[2026-1104-digitalocean-captura-vuelve-a-render-completo-tras-el-render-reducido-del-3-nov]] (escrita el 2026-11-04) identifica el render completo de esta página con una firma métrica: "**350 líneas y 3.298 palabras**", frente a "154 líneas y 825 palabras" del render reducido del 11-03.
> La captura del **2026-11-05** es **también un render completo** y sin embargo tiene **352 líneas** con las **mismas 3.298 palabras**. El recuento de líneas **no es una firma estable del modo de render**: dos capturas completas del mismo slug difieren en dos líneas por una línea en blanco inicial y un salto de línea final. Solo el `word_count` es estable (3298 en las dos).
> A esto se añade una corrección de unidades: la tabla de deltas verificados por el orquestador para este slug consigna "word_count 27622 -> 27624", pero **27622 y 27624 son los tamaños en bytes del fichero**, no el campo `word_count` del frontmatter — que **declara 3298 en ambas capturas, sin variación**. Ambas magnitudes no pueden describir a la vez el mismo campo.
> Marcado para juicio humano, no auto-resuelto: ni la métrica de "líneas" del átomo viejo ni la etiqueta "word_count" de la tabla de deltas deberían usarse sin corregir. El `## Claim` viejo no se reescribe.

## Nota de verificación
`wc -c` y `wc -l` sobre los dos ficheros; `grep '^word_count'` sobre el frontmatter (3298 en ambos); `tail -n +7 <11-04> | wc -w` = 3298 y `tail -n +8 <11-05> | wc -w` = 3298. El salto de línea final se verificó con `tail -c 20 | xxd`: el 11-04 termina en `6e 63 65 73` ("nces") sin `0a`, y el 11-05 en `6e 63 65 73 0a`. El `diff` entre ambos ficheros devuelve exactamente **cinco bloques de diferencia**: la línea `captured:`, la inserción de la línea en blanco 7, los dos hashes de assets de imagen CTA (`3b6aa732` → `c8a993a5`) y el salto de línea final.
