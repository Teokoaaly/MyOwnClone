---
id: 2026-12-06-lambda-instancias-b200-8x-configuracion
type: atom
certainty: solid
sources: [sources/2026-12-06-www-lambda-ai-6897b5b29fec16a2-cache.md]
links: ["[[2026-1104-lambda-anuncia-precios-nuevos-con-vigencia-el-16-de-noviembre-de-2026]]", "[[2026-1101-lambda-precio-sube-al-encoger-la-instancia]]"]
---

## Claim

The **NVIDIA HGX B200 8x instance** configured with 180 GiB VRAM, 208 vCPUs, 2900 GiB RAM, and 22 TiB SSD is priced at **$7.69/GPU/HR** under the new pricing effective November 16, 2026 (shown in the 2026-12-06 capture). This represents the largest self-serve configuration for B200 GPUs, where the per-GPU/HR rate is lower than smaller 4x, 2x, and 1x configurations ($7.79 and $7.99 respectively), reflecting the economy of scale built into the 8x instance family.

## Why It Matters

The 8x configuration's $7.69/GPU/HR rate is **3.8 % lower** than the 4x at $7.79 and **5.1 % lower** than the 1x at $7.99, making the 8x instance the cheapest per-GPU-way to purchase B200 self-serve GPU hours — but only if the user can utilize all 8 GPUs simultaneously. This contrasts with the H100 family, where the 8x price ($4.59) is 7.5 % cheaper than the 1x ($4.29), and underscores that the price premium for smaller instances is GPU-family-dependent: B200 shows a modest scale discount, while H100 shows a larger one.

## Nota de método

Extraída de la fila correspondiente de la tabla de Instancing pricing (8x plan) en `sources/2026-12-06-www-lambda-ai-6897b5b29fec16a2-cache.md` (línea 58): *NVIDIA HGX B200 | 180 GB | 208 | 2900 GiB | 22 TiB SSD | $7.69*. Verificada que esta cifra no aparecía en capturas previas del 31 de octubre, 1 o 2 de noviembre (donde el pie era solo *plus applicable sales tax/VAT/GST* sin mención de vigencia), confirmando que la captura del 6 de diciembre ya muestra las tarifas con fecha de vigencia aplicada.