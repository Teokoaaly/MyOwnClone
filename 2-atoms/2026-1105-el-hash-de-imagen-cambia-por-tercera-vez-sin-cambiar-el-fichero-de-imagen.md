---
id: 2026-1105-el-hash-de-imagen-cambia-por-tercera-vez-sin-cambiar-el-fichero-de-imagen
type: atom
certainty: solid
sources: [sources/2026-11-05-digitalocean-droplets-pricing.md]
links: ["[[2026-1104-digitalocean-captura-vuelve-a-render-completo-tras-el-render-reducido-del-3-nov]]", "[[2026-1105-el-word-count-no-cambia-pero-los-bytes-suman-dos]]", "[[2026-1104-hetzner-mismo-deploy-de-assets-pero-valores-distintos-en-los-widgets]]"]
---

## Claim
Las dos imágenes CTA de la página de precios de DigitalOcean (el wireframe y el gradiente morado del bloque "Start building today") se sirven con una URL de la forma `…/api/static-content/v1/images?src=%2F_do-www-marketing%2F<hash-de-deploy>%2F_next%2Fstatic%2Fmedia%2F<nombre>.<hash-del-fichero>.webp`, donde **el hash de deploy cambia en cada captura completa** mientras el **hash del nombre de fichero permanece idéntico**: `3ea1fb0a` (11-01 y 11-02) → `3b6aa732` (11-04) → **`c8a993a5` (11-05)**. El nombre del fichero no cambia en toda la serie: `cta-wireframe.8a8c56db.webp` y `cta-purple-gradient.d87c1eee.webp`. Es decir: **tres despliegues distintos del sitio web de DO, y en ninguno de ellos cambió ni un solo carácter del texto de la página**.

## Why It Matters
Este es el control que faltaba para el slug: separa **la señal de contenido** de la **señal de despliegue**. El hash de deploy cambia tres veces en la serie y **no se correlaciona con ningún cambio de precio, de región ni de FAQ** — la del 11-02 y la del 11-04 tienen builds distintos y precios idénticos, y la del 11-04 y la del 11-05 también, con la única diferencia de contenido en el bloque de Memphis. La consecuencia práctica es que **un cambio de hash de assets no es un indicio de cambio de producto**: la comprobación que de verdad importa es la comparación del texto, y la que se hizo en este turno (diff del cuerpo normalizado) da **cero diferencias de contenido**.

El valor añadido es además de método, no solo de esta página: el vault ya tiene documentado el caso inverso en Hetzner, donde el build de assets **no** cambiaba y los widgets dinámicos **sí** ([[2026-1104-hetzner-mismo-deploy-de-assets-pero-valores-distintos-en-los-widgets]]). Juntando los dos casos queda una regla utilizable: **el hash de deploy solo es informativo cuando el texto no cambia**; un build nuevo con texto idéntico significa que el proveedor redesplegó sin tocar precios, y un build igual con texto distinto significa que el texto cambió sin redesplegar. Ninguno de los dos, por sí solo, es una novedad de catálogo. Ver [[2026-1105-el-word-count-no-cambia-pero-los-bytes-suman-dos]].

## Nota de verificación
Los tres hashes de deploy se extrajeron de las URL de las dos imágenes CTA en `sources/2026-11-01-…`, `…2026-11-02-…`, `…2026-11-04-…` y `…2026-11-05-…` (patrón `_do-www-marketing%2F[0-9a-f]+%2F`), y los hashes de nombre de fichero (`8a8c56db`, `d87c1eee`) se compararon entre capturas: idénticos. La captura del **11-03** no contiene ninguna URL de asset (render reducido), y la del **10-31** tampoco. Este dato **no aparece en el texto visible de la página**: es un parámetro de URL de un asset y se usa aquí como marca de build, no como afirmación de la fuente.
