---
id: 2026-1105-assemblyai-las-seis-etiquetas-new-ya-no-senalan-novedad
type: atom
certainty: solid
sources: [sources/2026-11-05-assemblyai-pricing.md, sources/2026-11-04-assemblyai-pricing.md, sources/2026-11-02-assemblyai-pricing.md, sources/2026-11-01-assemblyai-pricing.md]
links: ["[[2026-1101-assemblyai-tts-15-por-millon-de-caracteres]]", "[[2026-1104-assemblyai-precios-estables-en-las-tres-capturas-completas]]", "[[2026-1105-assemblyai-el-carrusel-de-clientes-cambia-dovetail-por-aircall-y-bland]]"]
---

## Claim
La página de precios de AssemblyAI mantiene **seis etiquetas "New" idénticas en las cuatro capturas completas consecutivas** (11-01, 11-02, 11-04 y 11-05), cada una renderizada **dos veces** (en la tabla HTML y en la tabla en texto plano): **Medical Mode New** ($0,15/hr en pre-recorded), **Universal-3.6 Pro Realtime New** ($0,45/hr), **Voice Focus New** ($0,10/hr, "Not supported" en Universal-Streaming), **Sync API New** ($0,30/hr), **Dictation API New** ($0,62/hr) y **AssemblyAI-TTS-1 New** ($15/1M chars). Los conteos por etiqueta son idénticos en las cuatro capturas (2 y 2 cada una), y la captura del 11-05 no introduce ni retira ninguna. La única captura anterior que las mostraba parcialmente es la del 2026-10-31 (render reducido de 2.458 palabras), donde solo aparece **Medical Mode New** (una vez).

## Why It Matters
Convierte la etiqueta "New" en un **dato no-utilizable para fechar novedades**: "AssemblyAI-TTS-1 New" y "Sync API New" siguen marcadas como nuevas al menos cinco días después de la primera captura en la que el vault las vio (11-01 → 11-05), de modo que la etiqueta **no caduca y no distingue un lanzamiento reciente de uno de hace semanas**. Consecuencia práctica para el vault: al elegir proveedor de voz, la etiqueta "New" **no debe usarse como señal de recencia ni como criterio de descarte**; el criterio de descarte tiene que ser el precio y el ajuste funcional — el mismo criterio que ya aplicó el vault al distinguir el TTS por caracteres de la clonación de voz (ver [[2026-1101-assemblyai-tts-15-por-millon-de-caracteres]]). Y en el plano metodológico es un control negativo útil: demuestra que el vault **sí detecta lo que cambia** (los logos del carrusel sí se detectaron el 11-05, ver [[2026-1105-assemblyai-el-carrusel-de-clientes-cambia-dovetail-por-aircall-y-bland]]) mientras que los marcadores de novedad permanecen congelados. Lo que cambia en esta página es escaparate, no catálogo ni novelty markers.

## [FRICTION]
> [[2026-1101-assemblyai-tts-15-por-millon-de-caracteres]] (escrita hace 5 días) describe el producto transcribiendo literalmente la etiqueta del proveedor: "el modelo **AssemblyAI-TTS-1** ('New')", y lo mismo ocurre en [[2026-1101-assemblyai-sync-api-030-hora-y-134ms]] con "el Sync Speech-to-Text API de AssemblyAI ('New')".
> Ese átomo usa la etiqueta solo como parte de la cita del nombre, sin inferir recencia, así que no hay contradicción directa. Este átomo **sí acota su alcance**: la etiqueta es un literal de la página que **no caduca** (persiste en las cuatro capturas completas del 11-01 al 11-05), de modo que "New" describe la página, no la fecha del producto. Cualquier lectura de "novedad" apoyada solo en esa palabra sería inválida. Marcado para juicio humano, no auto-resuelto.
