---
id: 2026-1110-twilio-rcs-precio
type: atom
certainty: solid
sources: [sources/2026-11-10-twilio-sms-pricing-us.md]
links: ["[[2026-1101-twilio-rcs-mismo-precio-base-que-sms-pero-cargos-mas-caros]]", "[[2026-1101-twilio-segmento-de-160-caracteres-y-regla-de-concatenacion]]"]
---

## Claim

El precio de RCS en EE. UU. sigue la misma tarifa base que el SMS: **$0.0083 por segmento** para RCS Rich text (saliente e entrante), y **$0.022 por mensaje** para RCS Rich Media (outbound) o **$0.0165** (inbound). A diferencia del SMS, los mensajes de Rich Media se cobran por mensaje y no por segmento. El texto enriquecido de RCS está sujeto al mismo límite de 160 caracteres por segmento que el SMS (GSM-7 vs UCS-2), aunque el límite exacto de concatenación permanece en glosarios externos y no en la página de precios.

## Why It Matters

RCS introduce mensajería con medios a precio similar al SMS, pero con una estructura de cobro mixta: el texto rico por segmento y los medios por mensaje. Esto cambia el modelo de coste para mensajes que contienen imágenes o vídeo, ya que un mensaje de RCS Rich Media cuesta 2,65× más que un mensaje de RCS Rich text. Este átomo traza a la captura del 10 de noviembre de 2026, la cual es el render más reciente disponible del precio de RCS de Twilio para EE. UU.

## [FRICTION]

No hay fricción detectada: las tarifas de RCS de la captura del 10 de noviembre de 2026 son idénticas a las de la captura del 9 de noviembre de 2026 ([[2026-11-09-twilio-sms-pricing-rcs]]), por lo que ambas notas son coherentes y no presentan contradicción alguna.