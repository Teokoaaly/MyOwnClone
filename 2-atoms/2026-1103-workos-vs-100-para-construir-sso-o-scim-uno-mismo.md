---
id: 2026-1103-workos-vs-100-para-construir-sso-o-scim-uno-mismo
type: atom
certainty: solid
sources: [sources/2026-11-03-workos-pricing.md]
links: ["[[2026-1031-workos-sso-escalera-de-conexiones-125-100-80-65]]", "[[2026-1031-workos-directory-sync-misma-escalera-que-sso]]", "[[2026-1031-workos-conexion-por-cliente-corporativo-no-por-usuarios]]"]
---

## Claim
WorkOS ancla el precio de **SSO** y de **Directory Sync** contra el coste de construirlo en casa: el literal **"vs $100 to build it yourself"** aparece en el pie de **ambos** calculadores (SSO y Directory Sync), junto al total estimado. El precio real del SSO en el primer tramo es **$125/conexión**, es decir, WorkOS se sitúa **$25 por encima** del ancla de "constrúyelo tú" en la primera conexión y la iguala en la segunda.

## Why It Matters
Es el argumento de venta explícito de WorkOS para el cliente corporativo y define la vara de comparación del vault: no es "por asiento" ni "por llamada", es **"por conexión frente a coste de construir"** ([[2026-1031-workos-sso-escalera-de-conexiones-125-100-80-65]], [[2026-1031-workos-directory-sync-misma-escalera-que-sso]]). La lectura operativa para MyOwnClone es que **la primera conexión SSO de WorkOS ($125/mes) cuesta más que el supuesto "build it yourself" de $100** que la propia WorkOS usa como ancla: es decir, el argumento de la web es débil justo en el tramo en el que un SaaS en beta tendría su primer cliente enterprise, y solo se vuelve sólido a partir de la segunda conexión ($100) y claramente desde la tercera ($80). Es decir, la economía de WorkOS para el cliente B2B requiere **más de un cliente enterprise** para que el argumento de la página se cumpla — lo cual reinforces que la decisión de identidad es una decisión sobre el pipeline B2B, no sobre la plataforma ([[2026-1031-workos-conexion-por-cliente-corporativo-no-por-usuarios]]).

## Nota de verificación
Literal "vs $100 to build it yourself" bajo los bloques "### Single Sign-On" y "### Directory Sync" de sources/2026-11-03-workos-pricing.md, en ambos casos tras el total estimado y antes del CTA "Unlock annual discounts... / Schedule a call". La comparación de importes con el primer tramo ($125) y el segundo ($100) de la escalera es lectura operativa de este átomo.

## Actualización 2026-11-05
La sexta captura del slug (2026-11-05) **vuelve a imprimir el ancla en ambos bloques** (línea 151 en SSO y 254 en Directory Sync), por lo que es el **tercer volcado crudo consecutivo** que lo hace (11-03: 83 y 131; 11-04: 150 y 253; 11-05: 151 y 254). El volcado crudo del **10-31** solo lo traía en Directory Sync (195) y las capturas condensadas del 11-01 y 11-02 no lo traían en ninguna forma. La lectura operativa de este átomo —**la primera conexión a $125 supera el ancla de $100**— no se ve afectada. Ver [[2026-1105-workos-el-ancla-vs-100-to-build-it-yourself-aparece-en-ambos-bloques-en-tres-capturas-consecutivas]].
