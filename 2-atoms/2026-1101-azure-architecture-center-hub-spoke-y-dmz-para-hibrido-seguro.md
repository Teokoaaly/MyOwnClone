---
id: 2026-1101-azure-architecture-center-hub-spoke-y-dmz-para-hibrido-seguro
type: atom
certainty: solid
sources: [sources/2026-11-01-azure-architecture-center.md]
links: ["[[2026-1101-azure-architecture-center-arquitecturas-base-de-referencia]]", "[[2026-1022-sin-headers-de-seguridad]]", "[[2026-1022-multi-tenant-slug-unpublished]]"]
---

## Claim
El area de diseño "Secure and connect workloads" ("Design secure network topologies and layered defenses") incluye dos patrones de red concretos: la **topología hub-and-spoke** (`networking/architecture/hub-spoke`) y la **DMZ segura sobre VNet** para red híbrida (`reference-architectures/dmz/secure-vnet-dmz`).

## Why It Matters
Es el patrón de segmentación en dos capas que un SaaS multi-tenant necesita y que el vault hoy no tiene escrito: el hub centraliza la salida y el spoke aísla la carga por tenant. En el caso de MyOwnClone, el aislamiento de tenant está hoy resuelto **a nivel de aplicación** —el slug del tenant decide qué se filtra ([[2026-1022-multi-tenant-slug-unpublished]])—, lo que significa que un fallo de filtrado expone datos de otros tenants. El modelo hub-spoke/segmentación mueve parte de ese aislamiento a la capa de red, donde un error de configuración es visible por topología y no por logs. La otra lectura, más incómoda para el vault: **hub-and-spoke es una topología corporativa**, con un hub que cuesta money por diseño; a escala de ≤ €4/mes el equivalente razonable es una sola red con reglas de egress, no una jerarquía. El patrón importa como checklist (qué segmentar, dónde poner la DMZ), no como diseño a replicar.

## Actualización 2026-11-05 (segunda captura que renderiza el área de seguridad)
Fuente: `sources/2026-11-05-azure-architecture-center.md`. El área "Secure and connect workloads" —con sus tres destinos `security/security-get-started`, `networking/architecture/hub-spoke` y `reference-architectures/dmz/secure-vnet-dmz`— vuelve a renderizarse, en **URL absoluta**, tras dos capturas (11-02 y 11-04) que no la incluían. El claim pasa a estar sostenido por **dos** capturas (11-01 y 11-05): la segmentación en dos capas (hub centraliza la salida, spoke aísla la carga por tenant, DMZ para la parte híbrida) es el dato del center más firme del vault. Ver [[2026-1105-azure-architecture-center-el-area-de-seguridad-vuelve-con-url-absolutas-y-los-frameworks-tambien]].
