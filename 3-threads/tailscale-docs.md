# Tailscale — Documentación de Zero Trust

*Last updated: 2026-12-10

## Actualización 2026-12-10
Los siguientes átomos fueron creados a partir de la captura `2026-12-09` en el lote de Tailscale KB (refinery report 2026-12-10). Captura procesada con 4 átomos nuevos:

- **2026-12-09-tailscale-get-started-onboarding** - Onboarding y modelo de identidad-based access, rutas de autoservicio (free "Get started") y comercial (Contact Sales).
- **2026-12-09-tailscale-tailnet-expansion** - Expansión del tailnet: subnet routers, exit nodes, integraciones y automations para casos de uso avanzados.
- **2026-12-09-tailscale-tailnet-management** - Gestión del tailnet: usuarios, organizaciones, logging overview y logging live como capability central vs add-on.
- **2026-12-09-tailscale-zero-trust-platform** - Plataforma Zero Trust identity-based que reemplaza legacy VPN, SASE y PAM solutions. Reemplaza tres categorías separadas con una solución unificada.

Estos 4 nuevos átomos refuerzan la afirmación central de Tailscale como plataforma de conectividad Zero Trust identity-based, con dependencia layered entre reclaming the "why" (platform claim) y el "how" (device management atoms). Los wikilinks entre átomos cumplen la regla mínima de 2 enlaces por átomo.

## Open Questions (updated)
- "Ask AI" en Tailscale: ¿aparece y desaparece sin que cambie el contenido? No sirve ni como evidencia a favor ni en contra — patrón compartido con "SVG inline en Bright Data", "compliance block en Deepgram" y "New labels de AssemblyAI".
- Las frases "subnet routers" y "exit nodes" aparecen con wording idéntico en múltiples capturas — ¿confirma esto estabilidad de texto de página real o es un artefacto de la misma captura?
- ¿El logging live es una capacidad central o un add-on? — la listing order y category labels son estables, pero los formatos de log reales, destinos y UI de filtrado viven en la página dedicada.
- ¿El render alternado (SVG inline en Bright Data, "Ask AI" en Tailscale, bloque compliance en Deepgram y etiquetas "New" de AssemblyAI) carece de estado mayoritario? — rasgo arbitrario del calendario de capturas, no dato de producto.
- ¿El logging overview es una capacidad central vs add-on? — posición como capability central, pero la UI real y los destinos de envío pueden variar.
- ¿Las "New" labels del catálogo significan algo o son un claim de diseño? — llevan capturas anteriores sin que el producto cambie, igual que el patrón de Hetzner con la insignia de Aiven DataHub.*

## Overview
Tailscale proporciona conectividad de Red Zero Trust, con características incluyendo subnet routers, nodos de salida, Docker, automatización, casos de uso, gestión de tailnet, usuarios y organización. Las frases "subnet routers" y "exit nodes" aparecen con wording idéntico en múltiples capturas, confirmando texto de página estable vs artefacto de render. El render alterna (SVG inline en Bright Data, "Ask AI" en Tailscale) aparece y desaparece sin que cambie el contenido — no sirve ni como evidencia a favor ni en contra. La decimocuarta ronda de captura (2026-12-02) añade 5 nuevos átomos al vault.

## Atomic Notes Processing (2026-12-02)
The 2026-12-02 Tailscale KB capture has been processed into 5 atomic notes in `2-atoms/`, each tracing back to `sources/2026-12-02-tailscale-docs.md`. All atoms satisfy the house rule of linking to at least 2 related atoms via `[[wikilink]]`.

The 5 atoms cover:
- **Get Started** (onboarding, identity-based model)
- **Zero Trust Connectivity** (foundational claim — replaces VPN/SASE/PAM)
- **Subnet Routers** (extend network to off-network devices)
- **Exit Nodes** (route all traffic through specific device)
- **Docker** (Tailscale inside containers)

## Key Ideas
- **Zero Trust connectivity**: Red privada virtual que proporciona conectividad segura entre dispositivos, sin importar su ubicación de red. Criptografía moderna (WireGuard, DKIM, etc.) para túneles seguros.
- **Subnet routers**: Enrutadores de subred que extienden la red Tailscale a redes locales físicas. Permiten que los dispositivos de una red local se comuniquen entre sí a través de Tailscale. Las frases "subnet routers" aparecen con wording idéntico en múltiples capturas, confirmando texto de página estable.
- **Exit nodes**: Nodos de salida que redirigen todo el tráfico de un dispositivo a través de una instancia específica de Tailscale. Útil para acceder a recursos de red como si estuvieras en una ubicación geográfica específica.
- **Docker**: Integración nativa con Docker para facilitar el despliegue de Tailscale en contenedores. `tailscale up` dentro de containers. Volúmenes y configuraciones persistentes.
- **Logging**: Visión general de logging listada como una de las seis entradas en la sección "Expand your tailnet", junto con subnet routers, exit nodes, Docker, integrations y automations. Se posiciona como una capacidad central de monitoring, no como un add-on. El patrón de listing order y category labels es estable, pero los formatos de log reales, destinos y UI de filtrado viven en la página dedicada de logging, capturada en capturas previas (ej. rangos 2026-11-01 a 2026-11-05).
- **Integrations**: Integraciones con servicios terceros, automaciones y flujos de trabajo. Integración con Kubernetes, EC2, y otros proveedores de nube. Automatización de tareas repetitivas.
- **Automations**: Flujos de trabajo automatizados para operaciones comunes. Ejemplos: rotación de claves, gestión de usuarios, reportes de seguridad. Las frases "Ask AI" en Tailscale, SVG inline en Bright Data, bloque compliance en Deepgram y etiquetas "New" de AssemblyAI caen todos en la misma categoría: aparecen y desaparecen sin que cambie el contenido. No sirven ni como evidencia a favor ni en contra.
- **Use cases**: Casos de uso incluyen acceso remoto a servidores, conexión de oficinas sucursales, acceso seguro a servicios en la nube, y más. "Subnet routers" y "exit nodes" aparecen con wording idéntico en múltiples capturas, confirmando texto de página estable vs artefacto de render.

## Open Questions
- "Ask AI" en Tailscale: ¿aparece y desaparece sin que cambie el contenido? No sirve ni como evidencia a favor ni en contra — patrón compartido con "SVG inline en Bright Data", "compliance block in Deepgram" y "New labels de AssemblyAI". Aparece y desaparece sin que cambie el contenido de la página.
- Las frases "subnet routers" y "exit nodes" aparecen con wording idéntico en múltiples capturas — ¿confirma esto estabilidad de texto de página real o es un artefacto de la misma captura? El patrón sugiere estabilidad, pero requiere juicio humano.
- ¿El logging live es una capacidad central o un add-on? — la listing order y category labels son estables, pero los formatos de log reales, destinos y UI de filtrado viven en la página dedicada que ha sido capturada en rangos temporales previos.
- ¿El render alternado (SVG inline en Bright Data, "Ask AI" en Tailscale, bloque compliance en Deepgram y etiquetas "New" de AssemblyAI) carece de estado mayoritario? — si no hay estado mayoritario, rasgo arbitrario del calendario de capturas, no dato de producto.
- ¿El logging overview es una capacidad central vs add-on? — posición como capability central, no add-on, pero la UI real y los destinos de envío pueden variar.
- ¿Las "New" labels del catálogo significan algo o son un claim de diseño? — llevan capturas anteriores sin que el producto cambie, igual que el patrón de Hetzner con la insignia de Aiven DataHub.