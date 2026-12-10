# Lambda AI Pricing — GPU Instances and Clusters

*Last updated: 2026-12-05*

## Overview
Lambda ofrece instancias y clústeres de GPU con pricing por hora (GPU/hr) para cargas de trabajo de entrenamiento e inference. El pricing está estructurado en tramos por número de GPUs, con descuentos por escala para configuraciones mayores. Existen tres familias de GPU principales: H100, A100, y B200, cada una con diferentes configuraciones de VRAM y precios.

## Key Ideas
- **1-Click Clusters: H100**: Clusters production-ready desde 16 hasta 256 GPUs, con tres tramos tarifados de 16, 64 y 256 GPUs a $6.16/GPU/hr (2 semanas–1 año), $5.85/GPU/hr (64 GPUs) y $5.54/GPU/hr (256 GPUs); configuraciones de 1 año+ requieren contacto con ventas.
- **1-Click Clusters: A100**: Instancias con HGX A100 ofrecen 5 configuraciones de VRAM: 80GB a $3.19/GPU/hr (240 vCPUs, 1800GiB RAM, 19.5TiB SSD) y 40GB a $1.99/GPU/hr (124/60/30 vCPUs, 1800GiB RAM con 5.8/1.0/512GiB SSD respectivamente); también hay A10 (24GB) a $1.29/GPU/hr y A6000 (48GB) a $0.69-$1.09/GPU/hr dependiendo de vCPUs.
- **1-Click Clusters: B200**: Clusters con HGX B200: desde 16 hasta 2000+ GPUs, con tramos de 16, 64 y 256+ GPUs a $9.86/GPU/hr (2 semanas–1 año), $9.36/GPU/hr (64 GPUs) y $8.87/GPU/hr (256+ GPUs); configuraciones de 1 año+ requieren contacto con ventas.
- **Pricing by GPU family**: B200 es el premium (~$9.86/GPU/hr mínimo), H100 es el equilibrio (~$6.16/GPU/hr mínimo), A100 es la opción costo-efectiva para cargas que no requieren VRAM extrema ($1.99-$3.19/GPU/hr).
- **Volume discounts**: Significant price reductions at larger cluster sizes — 10% discount at 256 GPUs for H100, 10.3% for B200 at 256+ GPUs.
- **VRAM tiers**: Different VRAM capacities (40GB, 80GB, 180GB+) at different price points, with overlapping price ranges between configurations.

## Tier Disparities and Frictions
- **H100 vs. B200 pricing strategy**: H100 uses a different pricing structure than B200 — H100 offers ~10% discount at 256 GPUs while B200 offers 10.3%, suggesting different strategies for different market segments.
- **A100 configuration ambiguity**: 5 VRAM configurations with overlapping prices ($1.99 for both 40GB and $3.19 for both 80GB) can create confusion about which configuration to choose for a given workload — the VRAM difference may not always justify the price doubling.
- **Scale-up consistency**: H100 maintains consistent tier structure across captures, but the scale discount varies slightly between captures (10% vs 10.3%), suggesting potential price adjustment patterns.
- **B200 minimum access**: Minimum cluster size of 16 GPUs at $9.86/GPU/hr ($157.76/hora total) creates a high entry barrier for small workloads.
- **Annual pricing uncertainty**: Configurations of 1 year+ require contact with sales, creating price uncertainty for long-term planning.

## Open Questions
- Verify whether the 10% scale discount for H100 at 256 GPUs is consistent across captures or subject to change between pricing rounds.
- Track if the A100 VRAM configuration overlap ($1.99 for 40GB, $3.19 for 80GB) resolves with clearer usability boundaries or if users face persistent ambiguity.
- Determine if the B200 pricing structure ($9.86/$9.36/$8.87) maintains the 10.3% scale discount pattern observed in prior captures.
- Assess whether the contact-required-for-annual pricing model creates significant cost uncertainty for long-term workload budgeting.
- Evaluate if the A100 40GB/80GB price gap of $1.20/GPU/hr is justified by real-world performance differences across typical AI/ML workloads.

## Actualización 2026-12-05
- 4 nuevos átomos del 4 de diciembre de 2026 documentan Lambda AI pricing: 1-Click Clusters H100 a $6.16/GPU/hr (mínimo), A100 configuraciones de 40GB/80GB con precios superpuestos ($1.99/$3.19/GPU/hr), y B200 a $9.86/GPU/hr (mínimo). Los átomos confirman la estructura de tramos por número de GPUs y descuentos por escala. Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.
- Los 24 fricciones identificadas en la refinería de 2026-12-05 incluyen 0 fricciones Lambda específicas nuevas — los fricciones existentes sobre estructura de tramos y ambiguedad de configuración persisten.
- Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.
