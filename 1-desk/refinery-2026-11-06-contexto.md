---
type: desk-note
date: 2026-11-06
role: refinery-shared-context
---

# Contexto compartido del Refinery — 2026-11-06 (run 03:00)

Vault: `/home/haxth3/wiki`. Esta nota la leen TODOS los subagentes de este turno. No la modifiques.

## Contexto general

Este es el **sexto turno consecutivo** en que el Scout recaptura las mismas 15 URLs (la `reading-list.md` no rota desde 2026-10-29). Las capturas del `2026-11-05` son la **sexta** captura de cada slug (el slug de Lambda cambió de nombre: `lambda-gpu-pricing` → `lambda-ai-pricing`, pero es la misma URL `https://www.lambda.ai/pricing`).

El corpus ya atomizado tiene prefijos `2026-1024`, `2026-1026`, `2026-1031`, `2026-1101`, `2026-1102`, `2026-1103`, `2026-1104`.

**Consecuencia obligatoria:** NO generes átomos que repitan lo ya dicho. Un átomo nuevo debe aportar **una de estas cosas**:

1. **Novedad real**: una afirmación, cifra o contradicción que aparece en la captura del 2026-11-05 y no en las anteriores.
2. **Delta de captura**: la captura del 11-05 renderiza una sección que las anteriores no renderizaban (o al revés). El vault ya tiene átomos con este patrón.
3. **Confirmación de estabilidad**: la misma cifra aparece por sexta vez → átomo de estabilidad (patrón existente, p.ej. `2026-1104-*`).
4. **Contradicción / fricción**: la captura nueva contradice un átomo viejo, o dos secciones de la misma página se contradicen.

Si una idea de la fuente ya está cubierta por un átomo existente, **no crees un átomo nuevo**: enlázala desde el átomo nuevo más cercano o menciónala en "Why It Matters". Busca en `2-atoms/` con `search_files` por slug **y** por palabras clave del dato antes de escribir nada.

**Objetivo de volumen:** entre 3 y 7 átomos nuevos por captura. Si creas más, estás duplicando. Si no encuentras nada nuevo, crea 1 átomo de estabilidad o de "captura sin novedad" — eso también es un resultado válido y honesto.

## Deltas verificados por el orquestador (diff byte a byte 11-04 vs 11-05)

Estos son los cambios REALES que el diff detectó. **No repitas como atomizable un cambio que sea solo cosmético** (URLs de despliegue Vercel, hashes de assets, timestamps en query strings, salto de línea final, `captured:` en el frontmatter). Para esos, el átomo de estabilidad es lo honesto.

| Slug | Delta real |
|---|---|
| `aiven-pricing` | El enlace de navegación cambia de `Aiven DataHub` a `Aiven for DataHub`. word_count 2581→2582. Resto idéntico. |
| `assemblyai-pricing` | Los logos de clientes del carrusel cambian: `Dovetail` (avif) → `Aircall` (svg) + `Bland` (svg), repetido 4 veces. URLs de despliegue Vercel cambian. word_count 4663→4667. |
| `auth0-pricing` | **Sin cambios de contenido.** Solo `captured:` y salto de línea final. |
| `azure-architecture-center` | Aparece una sección nueva `## Get started` con "Browse architectures" y "Learn the fundamentals" (no estaba en 11-02 ni 11-04). word_count 272→381. |
| `backblaze-b2-storage-pricing` | El enlace "Contact Sales" lleva `?fresh=20261105`; el pie añade el enlace "Do Not Sell or Share My Personal Information"; el `date=` de la URL cambia. word_count 1228→1236. Sin cambio de precios. |
| `brightdata-pricing` | Los 8 logos que en 11-04 eran SVG inline **vacío** (`data:image/svg+xml,...<svg ...></svg>`) vuelven a renderizarse como **URLs reales** (`https://media.brightdata.com/2025/07/logo_cdnlogo.svg` etc.). word_count 11724→8922. |
| `clerk-pricing` | **Sin cambios de contenido.** Solo `captured:` y salto de línea final. |
| `cloudflare-r2-storage` | **Sin cambios de contenido.** Solo `captured:` y salto de línea final. |
| `deepgram-pricing` | **Sin cambios de contenido.** Solo `captured:` y salto de línea final. |
| `digitalocean-droplets-pricing` | Solo cambian los hashes de assets de imagen (`3b6aa732` → `c8a993a5`) y `captured:`. Sin cambio de precios ni de texto. |
| `hetzner-cloud` | Los widgets de ahorro cambian otra vez: `€ -27.` → `€ -344.`, `93` → `90`; `€ -30.` → `€ -373.`, `33` → `98`; `€ -203.` → `€ -2,506.`, `90` → `74`; `€ -27.` → `€ -344.`, `93` → `92`; `€ -30.` → `€ -374.`, `33` → `00`; `€ -203.` → `€ -2,506.`, `90` → `74`; y el bloque de customers `-€ -4,633.` → `-€ -7,833.` con `59` → `14`. |
| `lambda-ai-pricing` | **CAMBIO REAL DE PRECIO.** La tabla de 1-Click Instances sube **$1,00/GPU** en todas las filas: B200 180GB $6,69→**$7,69**; H100 80GB $3,99→**$4,59**; A100 80GB $2,79→**$3,19**; B200 SXM6 $6,79→**$7,79**; H100 SXM $4,09→**$4,69**; B200 SXM6 $6,89→**$7,89**; H100 SXM $4,19→**$4,79**; B200 SXM6 $6,99→**$7,99**; GH200 $2,29→**$2,59**; H100 SXM $4,29→**$4,89**; H100 PCIe $3,29→**$3,79**. Además el dominio cambia de `lambda.ai` a `lambda.com` en **todas** las URLs internas, y el pie pasa de *"New prices take effect November 16, 2026"* a *"**These** prices take effect November 16, 2026"*. word_count 918→920. |
| `tailscale-docs` | El render cambia de estructura: los enlaces pasan de relativos (`/docs/...`) a **absolutos** (`https://tailscale.com/docs/...`), los títulos se convierten en enlaces con salto de línea (`[**...**] \ \n \n descripción`), aparece la promoción *"Come build with Tailscale & AWS in SeattleSave your spot →"*, el badge "Last validated Feb 4, 2026" pasa a formato `Last validated: Feb 4, 2026 \|Copy as Markdown\| [View as Markdown](https://tailscale.com/docs.md)`, y aparece "Ask AI" al final. word_count 316→358. |
| `twilio-sms-pricing` | El titular cambia: *"Transparent, scalable, usage-based pricing for Twilio SMS and RCS"* → *"SMS and RCS pricing built to break even fast"*. El subtítulo cambia: *"Only pay for what you use. Don't get stalled by contracts, capacity planning, and rigid price models."* → *"Only pay for what you use and unlock volume discounts that scale automatically, so your margins improve as your reach does."*. La imagen hero cambia a `sms-rcs-pricing-hero_variant_1.png`. Sin cambios en la tabla de precios. |
| `workos-pricing` | **Sin cambios de contenido.** Solo `captured:` y salto de línea final. |

**Uso obligatorio de esta tabla:** verifícala tú mismo con `diff` entre la captura anterior y la nueva antes de escribir átomos. El diff es la verdad; esta tabla es una guía. Si tu `diff` contradice esta tabla, **manda la tabla y la realidad**.

## House Rules (texto íntegro — aplica TODO)

```
# House Rules — Léete esto antes de cualquier acción

## El Pipeline
- **0-raw/** : Capturas crudas. SOLO LECTURA. Nunca editar una captura cruda.
- **0-raw/archive/** : Capturas ya procesadas, movidas aquí por el Refinery.
- **1-desk/** : Espacio de trabajo temporal. Limpiar al final de cada turno.
- **2-atoms/** : Notas atómicas permanentes. Una idea por archivo. Núcleo del vault.
- **2-atoms/archive/** : Notas marcadas [RETIRED]. No se borra nada.
- **3-threads/** : Documentos de síntesis. Actualizar el thread relevante; no duplicar.
- **sources/** : Fuentes originales (artículos completos). SOLO LECTURA. Nunca modificar.
- **briefings/** : Briefings diarios y auditorías. Aquí se escribe de vuelta al humano.

## Directiva Principal
Toda nota atómica DEBE trazar a una fuente real en `sources/` o `0-raw/`.
Sin fuente no hay nota. No puedes escribir una afirmación que no esté en el material.
No rellenas huecos con información que suene plausible. Jamás.

## Reglas de Trabajo
1. Una idea por átomo. Si una fuente tiene 8 ideas, crea 8 átomos.
2. Antes de crear un átomo, busca en `2-atoms/` si ya existe uno para extender.
3. Cada átomo enlaza al menos a otros 2 átomos relacionados con `[[wikilink]]`.
4. Cuando un átomo nuevo contradice uno existente, añade un bloque `## [FRICTION]` al nuevo apuntando al viejo. Nunca sobrescribas silenciosamente una creencia previa.
5. Nunca borres. Marca las notas superadas como `[RETIRED]` y muévelas a `2-atoms/archive/`.
6. Termina cada turno actualizando el thread relevante en `3-threads/` y escribiendo un briefing.

## Autoridad
- Solo puedes escribir en: `1-desk/`, `2-atoms/`, `3-threads/`, `briefings/`.
- Cualquier acción destructiva o ambigua: **para y pregunta al humano**. No adivines.

## Formato de Átomo
---
id: YYYY-MMDD-slug
type: atom
certainty: tentative | solid | retired
sources: [sources/YYYY-MM-DD-filename.md]
links: ["[[nota-1]]", "[[nota-2]]"]
---

## Claim
(Una afirmación clara, una sola idea)

## Why It Matters
(Por qué esta idea es relevante en el contexto del vault)

## [FRICTION] (opcional, solo si hay conflicto)
> [[nota-conflictiva]] (escrita hace X semanas) afirma Y. Esta nota presiona eso porque Z.
> Ambas no pueden ser completamente correctas. Marcado para juicio humano, no auto-resuelto.
```

## Convenciones de esta tanda

- **Prefijo de átomo: `2026-1105-`** (la fecha de la captura, no la del run). Ejemplo: `2-atoms/2026-1105-hetzner-el-widget-de-ahorro-cambia-por-septima-vez.md`.
- **frontmatter `id:`** = mismo slug que el nombre de fichero, sin `.md`.
- **`sources:`** = `[sources/2026-11-05-<slug>.md]` (el slug exacto que te paso en tu tarea).
- **`links:`** = lista de strings con el **nombre completo del fichero** de otro átomo, incluyendo su prefijo de fecha: `"[[2026-1103-backblaze-b2-precios-estables-en-cuatro-capturas-consecutivas]]"`. Mínimo 2 links reales (verifica que el fichero existe).
- **`certainty`**: `solid` si el dato se repite en 2+ capturas o es una cifra literal inequívoca; `tentative` si es una afirmación única, un claim de marketing, o un dato de una sola captura no corroborada.
- **Cifras**: transcribe literalmente. No conviertas unidades, no apliques IVA, no normalices $/TB vs $/GB sin decirlo explícitamente. Si comparas dos proveedores, deja claro que son magnitudes distintas.
- **Distinción medición/claim**: si el texto dice "Save up to 20%", es un claim del proveedor, no un hecho verificado. Cítalo entre comillas.
- **Absencia de dato ≠ retirada**: si un render pierde una sección, no escribas "el precio X ha desaparecido". Escribe "esta captura no lo renderiza".
- **Escritura**: usa `write_file` con la ruta ABSOLUTA `/home/haxth3/wiki/2-atoms/<nombre>.md`. No uses `cat >` ni heredocs.

## Prohibiciones (duro)

- No modifiques `sources/`. No modifiques `0-raw/` (solo mover el fichero de captura al archivar).
- No modifiques átomos existentes, salvo **extensión** permitida: puedes añadir una sección `## Actualización 2026-11-05` al FINAL de un átomo viejo SOLO si (a) es un átomo del mismo slug que tú procesas, (b) la extensión es puramente aditiva (nueva captura corrobora o matiza), y (c) NO lo mueves a `2-atoms/archive/` ni cambias su `certainty`. En ese caso repórtalo en `ATOMS_EXTENDED`. Nunca reescribas el `## Claim` de un átomo viejo: la contradicción va en el átomo nuevo.
- No crees ficheros en `3-threads/` ni en `briefings/` (eso lo hace el orquestador).
- No crees ficheros en `1-desk/` salvo que necesites un borrador temporal (bórralo antes de terminar).
- No borres nada. No muevas átomos a `2-atoms/archive/` salvo que el átomo esté **literalmente** superado — y en ese caso, consérvalo, no lo borres. Ante la duda, no lo muevas: márcalo y repórtalo.
- No inventes cifras, fechas, condiciones ni nombres de producto. Si no está en el texto, no está.

## Movimiento de la captura (último paso)

Cuando hayas terminado todos los átomos de tu captura:

```
mv /home/haxth3/wiki/0-raw/2026-11-05-<slug>.md /home/haxth3/wiki/0-raw/archive/2026-11-06-2026-11-05-<slug>.md
```

(si ya existe un destino con ese nombre, añade sufijo `-2`, `-3`… y repórtalo).

## Formato del informe de retorno (obligatorio, exacto)

```
CAPTURE: 2026-11-05-<slug>.md
SOURCE: sources/2026-11-05-<slug>.md
PREV_CAPTURE: sources/<fecha>-<slug>.md
ATOMS_CREATED: <n> (lista de rutas 2-atoms/...)
ATOMS_EXTENDED: <n> (lista de rutas, o "0")
FRICTIONS_RAISED: <n> (lista de pares "nuevo -> viejo")
NOTES: <una línea sobre lo que aporta esta captura frente a la anterior>
ERRORS: <ninguno | descripción>
```
