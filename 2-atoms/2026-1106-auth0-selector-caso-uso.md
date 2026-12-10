---
id: 2026-1106-auth0-selector-caso-uso
type: atom
certainty: solid
sources: [sources/2026-11-06-auth0-pricing.md]
links: ["[[2026-1105-auth0-render-completo-identico-por-sexta-captura-consecutiva]]", "[[2026-1101-auth0-plan-free-25000-mau-sin-tarjeta]]"]
---

## Claim
La página de pricing de Auth0 incluye un selector interactivo **"WHAT IS YOUR USE CASE?"** (B2B / B2C) que cambia toda la disposición de pricing, features y add-ons mostrados. Cuando el usuario selecciona B2B, la tabla muestra precios y una columna de features para uso empresarial; al seleccionar B2C, muestra la columna de consumo con diferente estructura de precios y features. Este selector es el elemento dominante en el render 11-06 y determina qué contenido aparece en cada sección de la página.

## Why It Matters
La presencia de este selector interactivo significa que **el mismo URL de auth0.com/pricing produce contenido diferente dependiendo de la pestaña activa**. Para el vault, esto tiene implicaciones metodológicas importantes: las capturas realizadas sin especificar la pestaña B2B o B2C son incomparables, y las características mostradas (precios, features, add-ons) son específicas del modo seleccionado. El patrón es consistente con las friccionesalready documentadas donde la tarjeta de plan y el feature matrix no se reconcilian, pero aquí la causa es explícita — es un toggle de UI, no una discrepancia entre dos documentos. Esto valida la regla operativa de [[2026-1104-auth0-enterprise-mfa-incluido-en-b2c-essentials-pero-addon-en-b2b]] de que la tarjeta y la matriz deben leerse por columnas separadas, y la extiende al propio diseño de la página.

## [FRICTION]
> Las capturas previas del vault (11-01, 11-02, 11-04, 11-05) registraron el contenido del render completo sin hacer mención a la pestaña activa. Este átomo presiza que **atmos anteriores puedan haber estado leyendo la columna equivocada** (B2C en lugar de B2B o viceversa) sin el indicador correspondiente. Dado que el render completo 11-05 fue byte-a-byte idéntico en modo completo, el error solo afecta a los renders reducidos o a captures donde no se anotó la pestaña. La conclusión operativa queda suspendida pending human judgment: es posible que muchos átomos existentes implícitamente asuman un modo B2C o B2B sin declarar, y su validez dependa de cuál modo estaba activo en la captura original.