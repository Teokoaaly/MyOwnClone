---
id: 2026-1111-hetzner-ipv4-gratis-configuracion-default
type: atom
certainty: tentative
sources: [sources/2026-11-11-hetzner-cloud.md]
links: ["[[2026-1023-hetzner-ipv4-primario-incluido-o-costo-cero]]", "[[2026-1023-hetzner-cpx02-1-vcpu-5-99-al-mes]]"]
---

## Claim

La calculadora de Hetzner Cloud muestra en su configuración por defecto el conmutador **IPv6 only / Primary IPv4** seguido de **€ 0.00**, lo que indica que el IPv4 primario no tiene sobrecoste adicional en este despliegue. Captura del 2026-11-11.

## Why It Matters

El precio del IPv4 primario es una partida que habitualmente sorpende en el precio final de un VPS. En esta captura de 2026-11-11 el valor se muestra como € 0.00, manteniendo la configuración sin coste visible para el IPv4 primario. Esto es relevante para la superficie DNS del vault que tiene dominio público en IPv4 ([[2026-1022-live-verify-superficie-dns-reducida-a-dos-hosts]]), por lo que la decisión "IPv6 only" no es completamente gratuita para casos con requisito de IPv4 público. El hecho de que aparezca € 0.00 sugiere que, al menos en este momento de captura, no hay sobrecoste visible que afecte al presupuesto de ≤ €4/mes que se está contrastando.

## Nota de verificación

La captura del 2026-11-11 transcribe literalmente el bloque "IPv6 only / Primary IPv4" seguido de "**€ 0.00**" en la calculadora dentro de la configuración por defecto de CPX02 1 VCPU AMD a € 5.99/mes. La cifra € 0.00 y el propio conmutador están registrados sin modificar. Esta observación coincide con las capturas del 2026-10-31 y 2026-11-02 que también muestran € 0.00 para el IPv4 primario por defecto, confirmando que no ha habido regressión en el precio de la configuración estándar.