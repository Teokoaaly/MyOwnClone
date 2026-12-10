---
id: 2026-12-06-lambda-a10-nueva-entrada
type: atom
certainty: solid
sources: [sources/2026-12-06-www-lambda-ai-6897b5b29fec16a2-cache.md]
links: ["[[2026-1104-lambda-anuncia-precios-nuevos-con-vigencia-el-16-de-noviembre-de-2026]]", "[[2026-1101-lambda-precio-sube-al-encoger-la-instancia]]"]
---

## Claim

The **NVIDIA A10 GPU** appears as a new entry in the Lambda Labs instance pricing table at **$1.29/GPU/HR** in the 1x configuration, with 24 GiB VRAM, 30 vCPUs, 226 GiB RAM, and 1.3 TiB SSD (source: 2026-12-06 capture). The A10 sits between the A100 40 GB ($1.99/GPU/HR) and the A6000 ($1.09/GPU/HR) in price, and is the only GPU in the pricing table with exactly 24 GiB VRAM — all other entries are 40 GB, 80 GB, or 16/96 GiB. This is the first time the A10 has been documented in the vault's Lambda Labs pricing atoms.

## Why It Matters

The A10's position at $1.29/GPU/HR makes it **more expensive per-GPU-hour than the A6000 ($1.09)** but **significantly cheaper than the A100 40 GB ($1.99)**, positioning it as a mid-tier option for workloads that need more capability than an A6000 but cannot justify the A100 premium. Its 24 GiB VRAM also distinguishes it from the A100 family (40/80 GB) and places it in a niche between consumer-tier and professional GPAs. For the vault, this new entry updates the price floor for the NVIDIA product stack and adds a data point for cross-provider price comparison, since the A10 is not typically offered as a cloud GPU instance by other hyperscalers.

## [FRICTION]
> [[2026-11-09-lambda-ai-a10-1]] (escrita el 2026-11-09, a partir de `sources/2026-11-09-www-lambda-ai-pricing.md`) afirma que la A10 a **$1.29/GPU/hr** en configuración 1‑x con 24 GB VRAM, 30 vCPUs, 226 GiB RAM y 1.3 TiB SSD. **Ambas notas no pueden ser completamente correctas:** el presente átomo data del 2026-12-06 y registra la misma cifra y especificación técnica, pero desde una captura diferente del mismo source `sources/2026-12-06-www-lambda-ai-6897b5b29fec16a2-cache.md`. La coincidencia de precio ($1.29), VRAM (24 GB), vCPUs (30) y almacenamiento (1.3 TiB SSD) entre capturas distintas sugiere que el precio es estable y no ha cambiado entre el 9 y el 6 de diciembre, pero la redundancia de atoms sobre la misma fuente y configuración requiere juicio humano para determinar si deben consolidarse, reemplazarse mutuamente, o mantenerse como observaciones independientes de estabilidad de precios. Marcado para juicio humano, no auto-resuelto.

## Nota de método

Identificada en la fila de la tabla de Instancing pricing (1x plan) en `sources/2026-12-06-www-lambda-ai-6897b5b29fec16a2-cache.md` (línea 92): *NVIDIA A10 | 24 GB | 30 | 226 GiB | 1.3 TiB SSD | $1.29*. Buscada mediante búsqueda de la cadena "A10" en la captura; no aparece en ningún átomo previo de `2-atoms/`, confirmando que es una nueva entrada no documentada anteriormente en el vault.