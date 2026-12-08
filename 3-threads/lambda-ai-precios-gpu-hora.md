# Lambda AI — Precios de Clusters y GPU por Hora

*Last updated: 2026-12-03*

## Overview
Lambda AI has published stable per-GPU-hour pricing for both H100 and B200 1-Click Clusters across new atoms, with volume-tiered discounts that reduce the per-GPU cost as cluster size increases. Prices remained effective, and the vault tracks the shifting premium/discount relationship between cluster and instance pricing.

## Key Ideas
- **H100 cluster volume pricing**: 16 GPUs at $6.16/GPU/hr, 64 GPUs at $5.85/GPU/hr (10.1% reduction), and 256 GPUs at $5.54/GPU/hr (10.1% reduction from the 16-GPU tier), with custom pricing required for 1-year+ terms. The consistent 10%+ price drop per tier makes large-scale inference or training significantly more economical than small starts.
- **B200 cluster volume pricing**: 16 GPUs at $9.86/GPU/hr, 64 GPUs at $9.36/GPU/hr (~10.0% reduction), and 256+ GPUs at $8.87/GPU/hr. The parallel tier structure between H100 and B200 suggests a deliberate pricing strategy across GPU generations.
- **Cluster vs instance premium tracking**: The B200 16-GPU cluster tier carries a ~28% premium over the 1x instance rate of $7.69/GPU/hr, down from +47.4% on 2026-11-05. The H100 16-GPU cluster tier carries a ~34% premium over the 1x instance rate of $4.59/GPU/hr, down from +54.4% on 2026-11-05. Both premiums decreased because instance prices rose while cluster prices remained stable, meaning clusters are becoming relatively more competitive against on-demand instances.
- **1-year+ term requirement**: Custom pricing is required for commitments beyond 1 year, creating a self-serve boundary at the 1-year mark and necessitating sales-team conversations for long-term commitments.
- **Tax/VAT considerations**: Lambda lists all per-GPU-hour rates "plus applicable sales tax/VAT/GST," meaning the published rates are base amounts before regional tax addition. In VAT-registered jurisdictions, actual spend can be 10-25% higher than the listed base rates, which breaks simple hour-based cost projections and could push costs above the ≤ €4/month budget ceiling for GPU cloud workloads.

## New atoms from 2026-12-03 capture
- 7 átomos de Lambda AI creados a partir de la captura 2026-12-02: documentan pricing estable para clusters GPU con descuentos por volumen del 10%+ entre las tiers de 16/64/256 GPUs para H100 y B200, premium de cluster vs instance reducido (de +47.4% a +28% para B200, de +54.4% a +34% para H100) debido a aumentos de precios de instancias, sigue requiriéndose conversación de ventas para compromisos 1+ año, incertidumbre de impuestos (10-25%) sin resolver, y alineación de tiers de descuento con patrones de despliegue reales sin conocer. Los átomos confirman la estabilidad de pricing y los cambios relativos en el premium de cluster.

## Actualización 2026-11-07
Lambda AI ha publicado pricing estable per-GPU-hour para ambos H100 y B200 1-Click Clusters across nine new atoms, with volume-tiered discounts that reduce the per-GPU cost as cluster size increases. Prices remained effective November 16, 2026, though base instance rates increased, creating a shifting premium/discount relationship between cluster and instance pricing that the vault now tracks separately.

The 11-07 capture introduces 10 new atoms documenting the first Lambda instance price increase in the series: H100 instances rise from $3.99 to $4.59/GPU-hr (+15.2%), B200 from $6.69 to $7.69/GPU-hr (+15.1%). The increase applies only to base instances, not to cluster consumption or 1-Click tiers. A new atom confirms the footnote "These prices take effect November 16, 2026" — the 11-07 capture closes the cycle: the intermediate 11-05 capture showed the word change from "New prices" to "These prices," and the 11-07 capture confirms those figures.

## New atoms from 2026-11-07 capture
The 11-07 capture introduces 10 new atoms documenting the first Lambda instance price increase in the series: H100 instances rise from $3.99 to $4.59/GPU-hr (+15.2%), B200 from $6.69 to $7.69/GPU-hr (+15.1%). The increase applies only to base instances, not to cluster consumption or 1-Click tiers. A new atom confirms the footnote "These prices take effect November 16, 2026" — the 11-07 capture closes the cycle: the intermediate 11-05 capture showed the word change from "New prices" to "These prices," and the 11-07 capture confirms those figures.

## Actualización 2026-12-01
8 nuevos átomos del 1 de diciembre de 2026 documentan Lambda AI: pricing estable para clusters GPU con descuentos por volumen del 10%+ entre las tiers de 16/64/256 GPUs para H100 y B200, premium de cluster vs instance reducido (de +47.4% a +28% para B200, de +54.4% a +34% para H100) debido a aumentos de precios de instancias el 16 de noviembre, sigue requiriéndose conversación de ventas para compromisos 1+ año, incertidumbre de impuestos (10-25%) sin resolver, y alineación de tiers de descuento con patrones de despliegue reales sin conocer. Los átomos confirman la estabilidad de pricing y los cambios relativos en el premium de cluster.

## Open Questions
- **Whether the observed premium reduction (from +47.4% to +28% for B200, +54.4% to +34% for H100) will persist if instance prices stabilize, or if it was a one-time effect of the November 16 price increase.**
- Whether the tax unpredictability (10-25% variance) will lead the vault to adopt a budgeting convention of publishing post-tax rates or maintaining a separate tax-adjustment tracking thread.

## Actualización 2026-12-08
- 8 nuevos átomos del 7 de diciembre de 2026 documentan Lambda AI pricing GPU: pricing estable para clusters GPU con descuentos por volumen del 10%+ entre las tiers de 16/64/256 GPUs para H100 y B200, premium de cluster vs instance reducido (de +47.4% a +28% para B200, de +54.4% a +34% para H100) debido a aumentos de precios de instancias, sigue requiriéndose conversación de ventas para compromisos 1+ año, incertidumbre de impuestos (10-25%) sin resolver, y alineación de tiers de descuento con patrones de despliegue reales sin conocer. Los átomos confirman la estabilidad de pricing y los cambios relativos en el premium de cluster.
## Actualización 2026-12-03
- 7 átomos de Lambda AI creados a partir de la captura 2026-12-02: documentan pricing estable para clusters GPU con descuentos por volumen del 10%+ entre las tiers de 16/64/256 GPUs para H100 y B200, premium de cluster vs instance reducido (de +47.4% a +28% para B200, de +54.4% a +34% para H100) debido a aumentos de precios de instancias, sigue requiriéndose conversación de ventas para compromisos 1+ año, incertidumbre de impuestos (10-25%) sin resolver, y alineación de tiers de descuento con patrones de despliegue reales sin conocer. Los átomos confirman la estabilidad de pricing y los cambios relativos en el premium de cluster.