---
id: 2026-12-08-backblaze-b2-fundamentos
type: atom
certainty: solid
sources: [sources/2026-12-08-backblaze-cloud-storage-pricing.md]
links: ["[[2026-12-08-backblaze-b2-overdrive]]", "[[2026-12-08-backblaze-b2-precio-base]]"]
---

## Claim

Backblaze B2 es **"Always-hot object storage"**: "First 10GB storage is always free" y el bloque de fundamentos incluye **"Free 3x monthly egress"**, "No minimum file size fees", "No minimum storage duration fees" y "[Free API calls]" con Class A, B, C free y Class D a $0.004 por 10,000.

## Why It Matters

El modelo "Always-hot" significa que los datos están siempre disponibles para lectura, a diferencia de los sistemas de archival frío que cobran por recuperar o traer los datos. Esto hace a B2 adecuada para casos de uso donde el acceso frecuente es necesario (backup, recuperación, active archive) pero donde también se valora la simplicidad y costes predecibles. First 10GB free reduce la barrera de entrada para pequeños proyectos. Free 3x monthly egress compensa el patrón asimétrico de backup (mucho más escritura que lectura). No minimum file size/duration fees eliminan los compromisos rígidos. Free API calls (Clases A, B, C) eliminan el coste de operaciones de metadatos rutinarias. Juntas, estas cinco características hacen a B2 especialmente competitivo para workloads que necesitan acceso caliente frecuente sin la complejidad y costes de los hiperescaladores tradicionales.

## [FRICTION]

> Algunos sistemas de archival "cold" (como Glacier de AWS) cobran fees de recuperación (retrieval fees) que pueden ser significativos comparados con el coste de almacenamiento. B2's "Always-hot" model **no contradice** a esos sistemas — simplemente ofrece un punto en el espectro diferente: archival caliente vs archival frío. Ambas pueden ser ciertas: los sistemas cold optimizan para almacenamiento a largo plazo muy barato a cambio de costes de recuperación, mientras que B2 optimiza para acceso frecuente a costes competitivos sin fees de recuperación. Ambas no pueden ser completamente correctas para un usuario que necesite almacenamiento a largo plazo con acceso ocasional pero infrequente — el trade-off es entre coste de almacenamiento a largo plazo (cold) vs coste de acceso frecuente (hot). Marcado para juicio humano, no auto-resuelto.

## 2026-12-08 — captura actualizada

La captura del 2026-12-08 **confirma todas las características del modelo Always-hot**: "First 10GB storage is always free", "Free 3x monthly egress", "No minimum file size fees", "No minimum storage duration fees" y "[Free API calls]" con la estructura de clases A, B, C free y Class D a $0.004/10K. Todas aparecen en esta captura completa de 2.934 palabras, re-validando el modelo después de que capturas parciales anteriores habían omitido algunos detalles por renderizado degradado.