---
id: refinery-report-2026-11-06
type: desk-note
date: 2026-11-06
role: refinery-report
sources: [sources/2026-11-05-aiven-pricing.md, sources/2026-11-05-assemblyai-pricing.md, sources/2026-11-05-auth0-pricing.md, sources/2026-11-05-azure-architecture-center.md, sources/2026-11-05-backblaze-b2-storage-pricing.md, sources/2026-11-05-brightdata-pricing.md, sources/2026-11-05-clerk-pricing.md, sources/2026-11-05-cloudflare-r2-storage.md, sources/2026-11-05-deepgram-pricing.md, sources/2026-11-05-digitalocean-droplets-pricing.md, sources/2026-11-05-hetzner-cloud.md, sources/2026-11-05-lambda-ai-pricing.md, sources/2026-11-05-tailscale-docs.md, sources/2026-11-05-twilio-sms-pricing.md, sources/2026-11-05-workos-pricing.md]
---

# Refinery report — 2026-11-06

## Resumen ejecutivo

| Métrica | Valor |
|---|---|
| Capturas procesadas | **15** (las 15 del lote `2026-11-05`) |
| Átomos nuevos | **77** (prefijo `2026-1105-`) |
| Átomos extendidos | 0 (no se modificó ningún átomo previo) |
| Bloques `## [FRICTION]` | **44** átomos con fricción (59 pares nuevo→viejo) |
| Capturas archivadas | **15** en `0-raw/archive/2026-11-06-*` |
| Threads actualizados | **5** |
| Wikilinks rotos en átomos nuevos | **0** |
| Átomos sin `sources:` trazable | **0** |
| Errores de ejecución | ninguno |

La ronda es la **séptima vuelta** sobre los mismos 15 slugs canónicos. La diferencia con las rondas anteriores: **por primera vez hay una alza de precios real** (Lambda) y **por primera vez un slug captura contradice una regla que el propio vault había escrito** (Bright Data).

## Mapa de deltas verificados por captura

Los deltas se calcularon con `diff` entre `sources/2026-11-04-<slug>.md` y `sources/2026-11-05-<slug>.md` **antes** de delegar, y se delivered a cada subagente para que no los rediscribieran.

| Slug | Átomos | Delta principal | Tipo |
|---|---|---|---|
| `hetzner-cloud` | 6 | Techos "max/mo." ×12 (×57,6 sobre el precio de partida); comparador de tráfico con ahorro € -7.833,14 sobre operandos idénticos | Contradicción interna + pipeline |
| `lambda-ai-pricing` | 7 | **Alza real de Instances +13,1 % a +15,2 %**; clusters sin subir; URLs internas `lambda.ai` → `lambda.com` | **Novedad de precio** |
| `tailscale-docs` | 7 | URLs absolutas, promo de evento (luma.com), "Ask AI" reaparece, badge "Copy as Markdown" | Render + pipeline |
| `auth0-pricing` | 6 | Render completo idéntico byte a byte; contradicciones tarjeta↔matriz | Estabilidad + contradicción |
| `twilio-sms-pricing` | 6 | Render completo ×3; volumen 200.000 en el `alt` del hero sin precio | Estabilidad + contradicción |
| `azure-architecture-center` | 5 | **Tercer modo de render**: cuerpo completo sin navegación, 41 URLs absolutas | Render |
| `backblaze-b2-storage-pricing` | 5 | Precios estables ×6; token `fresh=20261105`; opt-out CCPA en el pie | Estabilidad + superficie |
| `workos-pricing` | 5 | Cuerpo idéntico ×6; ancla "vs $100" en ambos bloques ×3 volcados crudos | **Resolución de fricción** |
| `brightdata-pricing` | 5 | SVG inline vacío → URLs reales (**desmiente la regla del 11-04**) | **Contradicción** |
| `aiven-pricing` | 4 | "Aiven DataHub" → "Aiven for DataHub"; fricciones internas ×6 | Nomenclatura |
| `assemblyai-pricing` | 4 | Carrusel Dovetail → Aircall + Bland; `word_count` +4 explicado por tokens | Render |
| `clerk-pricing` | 4 | Idéntica salvo `captured:` y 2 bytes; contradicciones ×5 | Estabilidad |
| `deepgram-pricing` | 4 | Precios idénticos; compliance en 4 de 6 capturas | Estabilidad |
| `digitalocean-droplets-pricing` | 5 | 31 filas idénticas ×6; hash de deploy cambia ×3; enlaces v5 → `mem1` | Estabilidad |
| `cloudflare-r2-storage` | 4 | Quinta captura sin cambio; Data Retrieval $0,01/GB contra el titular de egreso gratis | Contradicción |

## Hallazgo principal: hay un alza de precios real, y no alcanza a las filas baratas

Es el único cambio de precio del lote, y aparece en Lambda:

- Instances suben por primera vez en la serie: B200 8x $6,69 → **$7,69**, H100 8x $3,99 → **$4,59**, H100 SXM → $4,69/$4,79/$4,89, H100 PCIe 1x $3,29 → **$3,79**, GH200 $2,29 → **$2,59**.
- El incremento **no es uniforme**: +13,1 % (GH200) a +15,2 % (H100 PCIe), en dólares absolutos de +$0,30 a +$1,00.
- **No alcanza a las filas de consumo**: Quadro RTX 6000 $0,69, A6000 $1,09, A10 $1,29 y los A100 a $1,99 no se mueven. No hay abaratamiento en el catálogo, solo alza selectiva.
- **Los clusters 1-Click no suben** (por sexta vez), así que el sobreprecio del cluster sobre la instancia se estrecha de +47,4 % a +28,2 % (B200) y de +54,4 % a +34,2 % (H100).

Consecuencia operativa para el objetivo de ≤ €4/mes: **el tramo barato de GPU no se está abaratando**, y la palanca sigue siendo el precio de entrada, no el egreso.

## Fricciones para juicio humano

Las 44 fricciones quedan en bloques `## [FRICTION]` de los átomos nuevos. **Ningún átomo previo se ha modificado**: las creencias anteriores se conservan y se señalan. Las que el Editor debería mirar primero:

1. **Hetzner — el widget de ahorro medio se desmiente con sus propios operandos.** Los operandos (AWS € 1.560,28 / Azure € 1.287,00 / Google € 1.326,50 / Hetzner € 0,00) llevan **tres capturas byte a byte congelados**, mientras el ahorro medio recorre € -4.634 → **€ -7.833**. Las diferencias suman € 4.173,78 y su media es € 1.391,26: la cifra declarada es **×1,88 sobre la suma** y **×5,63 sobre la media**. → `2026-1105-hetzner-ahorro-medio-7-833-con-tercera-captura-de-operandos-identicos`
2. **Hetzner — el multiplicador de los techos "max/mo." se multiplica por doce.** Al dividir cada techo por el precio de partida se obtiene un factor común a las tres familias dentro de cada captura (×57,579 / ×57,624 / ×57,639 el 11-05; ×4,663 / ×4,673 / ×4,688 el 11-04) con los precios de catálogo **sin mover**. Un widget cuyo multiplicador salta de 4,7 a 57,6 sin que cambie ninguna entrada no está calculando: está renderizando un número. → `2026-1105-hetzner-el-techo-max-mo-es-un-multiplo-constante-del-precio-de-partida`
3. **Bright Data — la regla "el render degradado es el estado mayoritario" queda desmentida.** El 11-05 vuelve a las URLs reales de logos, invirtiendo la proporción (3 renders con URL frente a 2 degradados). Un rasgo que alterna **no tiene estado mayoritario**: su frecuencia es un azar del calendario de capturas. → `2026-1105-brightdata-el-render-alterna-y-el-estado-degradado-ya-no-es-el-mayoritario`
4. **Auth0 — la tarjeta de plan y la feature matrix se contradicen en las dos columnas.** "Security Center" está en la tarjeta de Professional B2B pero el matrix B2B dice "Not available" hasta Enterprise; en B2C ocurre lo inverso. Home Realm Discovery, M2M Access for Organizations y Custom Token Exchange tienen el mismo patrón. Para un producto B2B, **la tarjeta es la fuente correcta**. → `2026-1105-auth0-security-center-incluido-en-la-tarjeta-b2b-pero-no-available-en-su-matriz`
5. **R2 — "egreso gratis" convive con una línea de cobro por GB recuperado** ("Infrequent Access Data Retrieval — $0,01 / GB") en la misma tabla que el titular. → `2026-1105-r2-data-retrieval-por-gb-choca-con-el-titular-de-egreso-gratis`
6. **Twilio — el único volumen nombrado (200.000 mensajes/mes) está en el `alt` de la imagen hero** y no tiene precio ni tramo en ninguna parte, mientras el subtítulo nuevo promete descuentos automáticos que no se publican. → `2026-1105-twilio-la-imagen-hero-publica-200-000-mensajes-sin-publicar-el-tramo-de-precio`
7. **Aiven — las tres fricciones internas se reproducen sin corregir por sexta vez** (4 logos de marketplace vs 3 en la FAQ; 9 códigos de región vs "100+ regions"; features marcadas como incluidas vs "No integrations or connection pooling" en Free y Developer). La repetición sin corrección las convierte en **fricciones del proveedor, no del extractor**. → `2026-1105-aiven-las-fricciones-internas-de-la-pagina-se-reproducen-sin-correccion`
8. **WorkOS — el ancla "vs $100 to build it yourself" queda resuelta por acumulación** (tres volcados crudos consecutivos en ambos bloques), lo que consolida que la primera conexión a $125 supera el ancla. → `2026-1105-workos-el-ancla-vs-100-to-build-it-yourself-aparece-en-ambos-bloques-en-tres-capturas-consecutivas`

## Reglas de pipeline que la ronda deja escritas

Tres reglas utilizables, derivadas de mediciones y no de intuición:

1. **Un rasgo que alterna no es un dato del producto.** "Ask AI" en Tailscale, el SVG inline en Bright Data, el bloque de compliance en Deepgram y las etiquetas "New" de AssemblyAI caen todos en la misma categoría: aparecen y desaparecen sin que cambie el contenido. No sirven ni como evidencia a favor ni en contra.
2. **Clasificar una captura por presencia de bloques y recuento de enlaces de contenido, nunca por `word_count`.** El 11-05 de Azure introduce un tercer modo de render (381 palabras, 41 enlaces) que rompe la dicotomía "completa vs reducida" con la que el vault trabajaba. Y el `word_count` de AssemblyAI (+4) queda explicado **exactamente** por tokens de markdown de logos, sin que cambie un precio.
3. **Los `?m=` de los assets y los tokens de frescura son relojes de despliegue utilizables.** El `?m=` de Hetzner es un timestamp Unix que fecha los despliegues (y revela dos despliegues el 3 de noviembre separados por 4 h 33 min); el `fresh=20261105` de Backblaze marca la frescura del formulario de ventas. Ambos permiten fechar un despliegue desde el propio fichero, sin depender del scout.

## Correcciones aplicadas por el orquestador

El orquestador auditó el trabajo de los subagentes y corrigió tres defectos antes de cerrar:

| Corrección | Motivo |
|---|---|
| Recuento de enlaces de dos átomos de Azure: 26 → **27 de contenido** (41 = 27 + 14 iconos) | El recuento no cuadraba con el total declarado; verificado con `re` sobre la fuente |
| Nombre y `id:` del átomo del GH200: "se acerca al H100 PCIe" → **"se aleja"** | El nombre contradecía su propio cuerpo: la distancia crece de $1,00 a $1,20 |
| Cita cruzada del átomo `word_count` en el thread del agregador | Atribuido a Bright Data cuando su fuente es DigitalOcean; reatribuido con la corrección explícita |

También se verificó por `grep` contra `sources/` que las cifras nuevas de Hetzner (−€ 7.833,14 / € 4.633,59 / € 5.378,26), Lambda ($2,59 GH200, $4,89 H100 SXM), Azure (sección `## Get started` con 4 tarjetas) y WorkOS (2 apariciones del ancla en el 11-05, 2 en el 11-04, 2 en el 11-03, 1 en el 10-31, 0 en el 11-01 y el 11-02) son exactas.

## Estado del vault tras el turno

- `0-raw/`: solo quedan `reading-list.md` y el fichero auxiliar `2026-10-25-heroku-pricing-processed.json`. Las 15 capturas están en `0-raw/archive/2026-11-06-*`.
- `2-atoms/`: 278 notas (201 previas + 77 nuevas). Ningún átomo previo modificado, ninguno borrado, ninguno `[RETIRED]`.
- `3-threads/`: 5 threads actualizados con una sección nueva cada uno y su `sources`/`links`/`updated` al día.
- `1-desk/`: se conserva `refinery-2026-11-06-contexto.md` (contexto compartido de la ronda) junto a este informe.

## Para el humano

Dos cosas que no se pueden resolver sin criterio humano:

1. **Hetzner y sus widgets.** Los precios de catálogo son estables por séptima vez; lo que se mueve son dos widgets que muestran números sin relación con lo que muestran al lado. El hilo usa hoy **solo el € 0,00/mo de egreso a 20 TB** y descarta el resto. Si alguien quiere usar el widget de ahorro medio como dato, hace falta decidir antes que no es citable.
2. **Lambda y la vigencia del 16 de noviembre.** El pie de tabla pasa a "These prices take effect November 16, 2026". Hay que decidir si el vault empieza a cotizar Lambda con los precios nuevos ya en vigor o mantiene ambos con fecha. **Ninguna cifra de Lambda del corpus es una oferta vigente sin matizar.**

Nada de lo anterior bloquea la operación del producto: las tres capas con partida de coste (hosting ≤ €4/mes, voz por uso, identidad B2B) conservan su lectura, y la ronda no introduce ningún precio que las mueva.
