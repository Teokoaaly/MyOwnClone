---
id: 2026-1105-los-cuatro-enlaces-de-v5-apuntan-a-la-region-mem1
type: atom
certainty: solid
sources: [sources/2026-11-05-digitalocean-droplets-pricing.md]
links: ["[[2026-1101-digitalocean-v5-droplets-precios-por-hora-y-sin-techo-de-672-horas]]", "[[2026-1105-memphis-persiste-en-la-sexta-captura-y-la-faq-de-regiones-sigue-con-trece]]", "[[2026-1102-digitalocean-tiene-regiones-europeas-amsterdam-londres-y-frankfurt]]"]
---

## Claim
Los **cuatro** enlaces "Get started" del bloque de v5 Droplets de la captura del **2026-11-05** llevan **todos** el parámetro `region=mem1` en la URL de activación (`cloud.digitalocean.com/registrations/new?activation_redirect=…%3Fregion%3Dmem1%26size%3D…`), para las cuatro configuraciones respectivamente: `s5-1vcpu-1gb-30gb` ($0.024/hora), `s5-2vcpu-4gb-30gb` ($0.052/hora), `g5-4vcpu-16gb-30gb` ($0.181/hora) y `g5-8vcpu-32gb-50gb` ($0.36/hora). Ningún otro enlace de la página lleva un parámetro de región. La captura **no declara a qué datacenter corresponde el código `mem1`** ni publica la disponibilidad de los v5 por región.

## Why It Matters
Este matiz estaba **dejado explícitamente sin resolver** por el átomo del 11-02: los enlaces de "Get started" de los v5 apuntan a `region=mem1`, lo que "sugiere que esas configuraciones **no están disponibles en todas las regiones**". La captura del 11-05 aporta dos cosas. Primera, que el patrón **no es casual ni de una configuración concreta**: los cuatro ejemplos de workload —compartida y dedicada, del más barato al más caro— están **fijados todos a la misma región**, de modo que los cuatro precios por hora que el vault usa como referencia son **precios de una sola región**, no el precio "de" los v5 en general. Segunda, y esta es la conexión relevante para este turno: el código `mem1` aparece en la misma captura en que **Memphis entra en la lista oficial de datacenters** ([[2026-1105-memphis-persiste-en-la-sexta-captura-y-la-faq-de-regiones-sigue-con-trece]]), lo que hace **coherente** la hipótesis de que `mem1` sea el código de Memphis —**pero la captura no lo afirma**, y el vault no puede darlo por hecho.

La consecuencia práctica para el thread de hosting barato: **el precio de referencia de $0.181/hora para 4 vCPU / 16 GB dedicados queda anclado a una región Americans concreta**, y no hay forma, con esta fuente, de saber si el mismo precio aplica en **Amsterdam, Londres o Fráncfort** — las tres regiones europeas que sí importan al requisito del vault ([[2026-1102-digitalocean-tiene-regiones-europeas-amsterdam-londres-y-frankfurt]]). Es decir: **la cifra más comparable del v5 es, hoy, la menos portable del vault**.

## Nota de verificación
Los cuatro parámetros `region%3Dmem1` se contaron sobre `sources/2026-11-05-digitalocean-droplets-pricing.md` (8 ocurrencias = 4 enlaces × 2, por aparecer el parámetro tanto en `activation_redirect` como en `redirect_url`). El mismo patrón con 8 ocurrencias aparece en las capturas del 11-01, del 11-02 y del 11-04; la del 11-03 no renderiza el bloque v5. **La captura no contiene la cadena "mem1" fuera de esas URLs**, ni ningún enlace con otro código de región, ni una tabla que relacione códigos de región con nombres de datacenter: la asociación `mem1` → Memphis es una **inferencia del nombre**, no un dato publicado, y queda marcada como tal.
