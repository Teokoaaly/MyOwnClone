---
id: 2026-1105-tailscale-primera-promo-de-evento-en-seattle-con-aws
type: atom
certainty: solid
sources: [sources/2026-11-05-tailscale-docs.md]
links: ["[[2026-1101-tailscale-kb-captura-26-lineas-utiles-y-340-de-navegacion-duplicada]]", "[[2026-1104-tailscale-el-render-del-11-04-resalta-los-titulos-en-negrita]]", "[[2026-1105-tailscale-ask-ai-vuelve-a-renderizarse-por-segunda-vez]]"]
---

## Claim
La sexta captura de `tailscale.com/kb` (2026-11-05) es la **primera del corpus en que aparece una promoción de evento**: la línea de apertura del fichero es `[Come build with Tailscale & AWS in SeattleSave your spot →](https://luma.com/5s8exh6c)`. El recuento de `luma.com` es **1** en el 11-05 y **0** en las cinco capturas anteriores (10-31, 11-01, 11-02, 11-03, 11-04). El texto está mal pegado en el render ("SeattleSave", sin espacio) y apunta a un destino externo a `tailscale.com` (Luma, plataforma de eventos). Es contenido de marketing, no documentación: describe un evento presencial en Seattle ("Come build with Tailscale & AWS in Seattle", "Save your spot →") y **no enuncia ninguna cifra de precio, fecha, ciudad más precisa ni condiciones**.

## Why It Matters
Sirve como **prueba de que el fetcher recoge banners de marketing fuera del cuerpo documental**, que es exactamente el tipo de contaminante que [[2026-1101-tailscale-kb-captura-26-lineas-utiles-y-340-de-navegacion-duplicada]] ya había medido en la captura del 11-01 (340 de 630 líneas de navegación duplicada) pero en una forma nueva: no es navegación interna repetida sino un **enlace saliente a una plataforma de terceros**. Consecuencia para el pipeline: cuando se recaptura un índice de documentación hay que filtrar explícitamente los enlaces a dominios externos, no solo las repeticiones de navegación; y cuando se comparan dos capturas de este slug, el hash del cuerpo ya no es comparable porque un banner de campaña cambia entre semanas. La ausencia del banner en las cinco capturas previas **no** significa que el evento no existiera antes: solo que el render del 11-05 es el primero del corpus que lo incluye, así que la fecha del evento es indeterminable con este material. Límite explícito: es un claim de marketing del proveedor, no un hecho verificado, y no aporta nada al eje económico del vault (no hay cifra) ni al eje técnico (no describe ninguna función de Tailscale).
