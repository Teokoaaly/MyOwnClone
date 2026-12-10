---
id: 2026-1105-twilio-la-imagen-hero-publica-200-000-mensajes-sin-publicar-el-tramo-de-precio
type: atom
certainty: solid
sources: [sources/2026-11-05-twilio-sms-pricing.md]
links: ["[[2026-1105-twilio-tercera-imagen-hero-distinta-en-seis-capturas]]", "[[2026-1101-twilio-addons-de-features-y-descuentos-no-publicados]]", "[[2026-1104-twilio-panhandle-telecom-aparece-en-los-dos-grupos-a-y-b]]"]
---

## Claim
La página de precios de Twilio publica **una sola cifra de volumen en toda la página**, y no está en ninguna tabla: está en el **texto alternativo de las dos imágenes hero** — *"Smiling man in glasses using a tablet, speech bubble icon, text Monthly Outbound 200,000 Messages."* Es decir, Twilio muestra en el banner principal la etiqueta **"Monthly Outbound 200,000 Messages"**, pero la tabla de SMS/MMS solo ofrece una fila por tipo de número (long code, toll-free, short code) con **$0.0083** por segmento, **sin ninguna columna de tramo por volumen**. En la captura del **2026-11-05** esto es especialmente coherente con el nuevo subtítulo —*"unlock volume discounts that scale automatically"*— pero también es incoherente con él: el único volumen nombrado en la página **no tiene precio asociado en ninguna parte**, ni tramo, ni porcentaje de descuento.

## Why It Matters
Aporta el **único dato numérico nuevo** de esta captura y es una pieza de método, no de precio. Dos consecuencias. (1) La cifra de 200.000 mensajes/mes es la escala de referencia que la propia página eligió para ilustrarse: es el orden de magnitud con el que Twilio visualiza a su cliente típico, muy por encima del volumen del vault (cientos de verificaciones al mes, ~$12,80/mes) — y **a ese volumen el precio aplicable sigue siendo el de lista**, porque el tramo negociado no se publica ([[2026-1101-twilio-addons-de-features-y-descuentos-no-publicados]]). (2) Para el pipeline de extracción: un dato que solo existe en el `alt` de una imagen es **fácil de perder y no es cotizable**; si el extractor deja de renderizar el `alt` (como en la captura degradada del 11-03), esa cifra desaparece sin que nadie lo note, y no debe interpretarse como una retirada de precio. Es una nota de fidelidad más que una cifra de coste, y encaja con la série de contradicciones internas de la página — como que un mismo operador, Panhandle Telecom, figure en los grupos A y B con tarifas distintas ([[2026-1104-twilio-panhandle-telecom-aparece-en-los-dos-grupos-a-y-b]]) — que hacen que el precio real no sea determinable desde el documento público.
