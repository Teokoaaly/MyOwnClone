---
id: 2026-1105-lambda-todas-las-urls-internas-pasan-de-lambda-ai-a-lambda-com
type: atom
certainty: solid
sources: [sources/2026-11-05-lambda-ai-pricing.md]
links: ["[[2026-1104-lambda-captura-reducida-a-las-tablas-sin-cromo-ni-pie-de-pagina]]", "[[2026-1102-lambda-cambia-el-rotulo-de-los-modelos-entre-capturas]]", "[[2026-1101-lambda-dos-lineas-de-producto-instances-y-clusters]]"]
---

## Claim
En la captura del 2026-11-05 **todas las URLs internas del cuerpo pasan de `lambda.ai` a `lambda.com`**: aparecen 13 tokens `lambda.com` y ningún `lambda.ai` en el cuerpo, sobre **6 URLs distintas** — `/pricing#main-content`, `/sign-up`, `/talk-to-an-engineer`, `/1-click-clusters`, `/talk-to-our-team` y `/talk-to-our-team?intent=cluster` (esta última repetida en los cuatro CTA de las tablas de clusters). **El campo `url:` del frontmatter sigue siendo `https://www.lambda.ai/pricing`**: la página se sigue capturando desde `lambda.ai` pero ya enlaza íntegramente a `lambda.com`.

## Why It Matters
Es una señal de que **Lambda está trasladando su dominio de marca** (de `.ai` a `.com`), no un artefacto de render: afecta a navegación y a CTA, no a assets ni a URLs de despliegue. Dos consecuencias prácticas para el vault. La primera, de **identidad de la fuente**: el slug del Scout cambió de `lambda-gpu-pricing` a `lambda-ai-pricing` en esta ronda, pero la URL de fondo es la misma (`https://www.lambda.ai/pricing`); lo que se ve ahora es que el sitio se prepara para `lambda.com`, así que **las próximas capturas pueden llegar desde otro dominio con el mismo contenido**, y eso obliga a no usar el dominio como criterio de identidad de slug en el corpus. La segunda, de **higiene de cita**: cualquier cita de esta fuente debe llevar su fecha de captura, porque el dominio es un indicador de que la página está en transición —mismo criterio que ya se aplica al rótulo del producto, que tampoco es un dato estable entre capturas ([[2026-1102-lambda-cambia-el-rotulo-de-los-modelos-entre-capturas]]). El resto del render sigue siendo un recorte limpio solo de la zona de precios, como el 11-04 ([[2026-1104-lambda-captura-reducida-a-las-tablas-sin-cromo-ni-pie-de-pagina]]), y las dos líneas de producto con sus CTA diferenciados siguen igual ([[2026-1101-lambda-dos-lineas-de-producto-instances-y-clusters]]).

## Nota de método
`diff` entre `sources/2026-11-04-lambda-gpu-pricing.md` y `sources/2026-11-05-lambda-ai-pricing.md`: las 13 apariciones de `lambda.ai` en el cuerpo pasan a `lambda.com`; el `url:` del frontmatter no cambia. Recuento con `grep -o` sobre el fichero nuevo: 13 tokens `lambda.com`, 0 tokens `lambda.ai` en el cuerpo, 6 URLs distintas.
