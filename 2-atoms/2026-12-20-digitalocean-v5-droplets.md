--- 
id: 2026-12-20-digitalocean-v5-droplets
type: atom
certainty: solid
sources: [sources/2026-12-20-droplet-pricing-digitalocean-1.md]
links: ["[[2026-12-20-digitalocean-per-second-billing]]", "[[2026-12-20-digitalocean-cpu-optimized-droplets]]"]
--- 

## Claim
v5 Droplets are DigitalOcean's 5th generation infrastructure, built on AMD EPYC processors. They include Shared and General Purpose variants, catering to a wide range of workloads from development to production. v5 Droplets offer improved performance per dollar compared to previous generations, with particular strength in video transcoding, AI/ML inference, and high-traffic web servers.

## Why It Matters
The v5 generation represents a significant leap in price-performance for DigitalOcean customers. The AMD EPYC platform provides competitive performance for video transcoding, AI/ML inference, and high-traffic web serving workloads. The Shared variant offers an entry point for lightweight workloads, while the General Purpose variant provides dedicated CPU for more demanding applications. This generation broadens the appeal of Droplets to AI/ML and media workloads that previously may have looked elsewhere for infrastructure.

## Friction
The Shared v5 variant may not suit consistent-performance workloads that require guaranteed CPU allocation, as sharing CPU resources can lead to variability in performance. AMD compatibility considerations may affect certain ML frameworks that are optimized for x86_64 or specific instruction sets. Users should verify that their specific workloads and software stacks are compatible with the AMD EPYC architecture before committing to v5 Droplets for production AI/ML workloads.