---
id: 2026-12-07-digitalocean-per-second-billing
type: atom
certainty: solid
sources: [sources/2026-12-07-digitalocean-droplets-pricing.md]
links: ["[[2026-1101-digitalocean-facturacion-por-segundo-con-minimo-de-60-segundos]]", "[[2026-1101-digitalocean-el-precio-mensual-es-exactamente-672-horas-de-tarifa-horaria]]"]
---

## Claim
Desde el **1 de enero de 2026**, DigitalOcean factura los Droplets **por segundo**, con un **mínimo de 60 segundos o $0.01, el mayor de los dos**. Esta granularidad permite un control de costos verdaderamente fino, reduciendo significativamente el gasto en cargas de trabajo efímeras como trabajos por lotes y pruebas automatizadas.

## Why It Matters
Esta representa un cambio de paradigma frente a la facturación por hora tradicional: al cobrar por segundo, los usuarios solo pagan el tiempo efectivo de uso, lo que hace viable el patrón de "apagar el servidor cuando no se usa" como verdadera palanca de costo y no solo de riesgo. Para stacks como MyOwnClone donde la inferencia es intermitente, la factura mensual se acerca al coste variable de la inferencia y se aleja del coste fijo de plataforma. Esta granularidad también habilita casos de uso que antes eran prohibitivos con la facturación hora-a-hora, alineándose con el modelo de Hetzner —$0.0096/h con un mínimo igualmente pequeño— pero llevando la precisión un orden de magnitud más allá al nivel del segundo.

## [FRICTION]
> [[2026-1101-digitalocean-facturacion-por-segundo-con-minimo-de-60-segundos]] describe el mismo modelo de facturación por segundo con mínimo de 60 s / $0.01, verificado en capturas previas del 11-01, 11-02 y 11-03. Esta captura del 12-07 confirma la redacción idéntica: "Effective January 1, 2026, we're moving to per-second billing (with a minimum charge of 60 seconds or $0.01, whichever is higher)". No hay contradicción — solo reforzamiento consistente a través de múltiples capturas. El mínimo de 60 s / $0.01 queda re-verificado con datos frescos.

---