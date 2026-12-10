---
id: 2026-1105-twilio-tercera-imagen-hero-distinta-en-seis-capturas
type: atom
certainty: solid
sources: [sources/2026-11-05-twilio-sms-pricing.md]
links: ["[[2026-1105-twilio-el-titular-break-even-fast-reaparece-por-tercera-vez]]", "[[2026-1104-twilio-el-render-completo-restaurado-resuelve-la-friccion-del-11-03]]", "[[2026-1104-twilio-el-titular-vuelve-al-del-1-de-noviembre-tras-el-del-2-y-3]]"]
---

## Claim
El encabezado de la página de precios de Twilio renderiza **dos imágenes hero** (una para escritorio y otra para móvil, con el mismo texto alternativo *"Smiling man in glasses using a tablet, speech bubble icon, text Monthly Outbound 200,000 Messages."*) y en la captura del **2026-11-05** la primera de las dos apunta a una **URL de asset nunca vista en este vault**: `.../messaging/sms/pricing/sms-rcs-pricing-hero_variant_1.png/_jcr_content/renditions/compressed-original.webp`. En las cinco capturas anteriores solo constaban dos assets distintos: `sms-rcs-pricing-hero.png/_jcr_content/renditions/compressed-original.webp` (11-01 y 11-04, y también como segunda imagen del 11-02 y del 11-05) y `sms-rcs-pricing-hero_variant_2.png` **sin** el sufijo de render (`/_jcr_content/renditions/compressed-original.webp`), tal y como aparece en el 11-02. El 11-05 introduce por tanto un **tercer nombre de asset** y un **tercer formato de URL** (con y sin la ruta de renditions).

## Why It Matters
El hero es la **variable que sí acompaña al cambio de copy**: en el 11-02 el titular cambió y el asset pasó a `_variant_2` (sin renditions); en el 11-05 el titular vuelve al de esa variante pero con `_variant_1` (con renditions). Es decir, **la rotación de imágenes no está sincronizada con la rotación de titulares**, lo que refuerza que hay al menos dos variables independientes en juego —copy y asset— y que ninguna de las dos es una señal de precio (ver [[2026-1105-twilio-el-titular-break-even-fast-reaparece-por-tercera-vez]]). La segunda lectura es de fidelidad de captura: la diferencia entre la URL con y sin `/_jcr_content/renditions/compressed-original.webp` es un **detalle de render del extractor**, no una diferencia de precio ni de oferta, así que un pipeline que compare URLs de assets debe normalizar ese sufijo antes de declarear un cambio — es el mismo cuidado que exige el criterio ya asentado en [[2026-1104-twilio-el-render-completo-restaurado-resuelve-la-friccion-del-11-03]].
