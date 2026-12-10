---
id: 2026-1110-twilio-cargos-de-operador
type: atom
certainty: solid
sources: [sources/2026-11-10-twilio-sms-pricing-us.md]
links: ["[[2026-11-07-twilio-sms-pricing-carrier-fees]]", "[[2026-1101-twilio-cargos-de-operador-por-sms-y-costo-real-por-mensaje]]"]
---

## Claim

Twilio traslada los cargos de operador por mensaje sin margen adicional, variando por tipo de número y carrier. Para long codes: AT&T $0.0035, T-Mobile $0.0045, Verizon $0.005, US Cellular $0.005, resto de operadores $0.0042. Para toll-free: misma estructura que long codes (AT&T $0.0035, T-Mobile $0.0045/$0.0025, Verizon $0.005, US Cellular $0.0045, resto $0.0042). Para short code: los grupos A y B tienen cargos de $0.0025 y $0.0042 respectivamente (solo outbound), y los short codes FTEU cobran **$0.02** por outbound. El costo efectivo por SMS saliente de un segmento queda en **$0.0108–$0.0133** ($0.0283 en FTEU). La página declara: *"Twilio passes the fees through so you know exactly what you're paying, without increasing the price charged by the carriers."*

## Why It Matters

Los cargos de operador pueden suponer entre un 30 % y un 60 % adicional sobre la tarifa base de $0.0083 por segmento. Con el cargo de operador incluido, el costo de una verificación por SMS en EE. UU. queda en ~$0.012–$0.013, muy por debajo de los $0.1026–$8.8897 que cobra 5sim por una activación, pero el recargo depende del carrier destino. Este átomo traza a la captura del 10 de noviembre de 2026, que es el render más reciente de la página de cargos de operador de Twilio para EE. UU.

## [FRICTION]

No hay fricción detectada: la captura del 10 de noviembre de 2026 reproduce idénticamente las cinco tablas de cargos de operador (RCS, long code, toll-free, short code y FTEU) que la captura del 9 de noviembre de 2026 ([[2026-11-07-twilio-sms-pricing-carrier-fees]]), confirmando la estabilidad de estos precios a lo largo de las capturas consecutivas. No hay variación de cifras entre el 1 y el 10 de noviembre de 2026.