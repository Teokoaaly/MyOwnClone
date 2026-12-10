---
id: 2026-11-11-digitalocean-v5-droplets
type: atom
certainty: solid
sources: [sources/2026-11-11-digitalocean-droplets.md]
links: ["[[2026-11-11-digitalocean-per-second-billing]]", "[[2026-11-11-digitalocean-general-purpose]]"]
---

## Claim

v5 Droplets are workload-optimized compute powered by 5th Gen AMD EPYC processors, delivering up to 30% higher per-core performance versus prior-generation DigitalOcean Droplets. Configuration is independent: users pick vCPU, memory, and storage and pay only for the resources used, with hourly pricing based on actual usage.

## Why It Matters

v5 Droplets represent the latest generation of DigitalOcean's compute offering with significant per-core performance improvements. The independent configuration of vCPU, memory, and storage allows precise resource matching to workload needs, avoiding over-provisioning. The 30% performance improvement per core versus prior generations makes v5 particularly attractive for compute-intensive workloads like AI/ML tools, agentic platforms, high-traffic distributed applications, video/audio transcoding, and other demanding workloads that benefit from AMD EPYC's architecture improvements.

## Friction>

> The capture states v5 Droplets provide "up to 30% higher per-core performance" based on internal DigitalOcean testing, but does not specify the benchmark suite, workload mix, or comparison baseline (which prior generation). Real-world performance gains may vary significantly depending on the specific workload. Additionally, v5 configurations reference `region=mem1` in Get started links, suggesting availability may be limited to certain regions, though the capture does not enumerate which regions support v5.

---