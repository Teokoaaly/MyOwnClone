# Briefing: Procesamiento de captura 2026-12-02-hetzner-cloud.md

## Hecho
Se procesó la captura de Hetzner Cloud del 2026-12-02 en 7 átomos atómicos, siguiendo el protocolo de creación de átomos. Cada átomo enlaza a al menos 2 átomos relacionados del vault. Se marcó fricción con átomo existente de costes optimizados.

## Átomos creados

1. **2026-12-02-hetzner-cloud-affordable** - Hetzner Cloud ofrece servicios de hosting cloud accesibles diseñados para proyectos exigentes, con soluciones fáciles de usar, flexibles y seguras que comienzan desde €0.00/mes. Enlaces a [[2026-12-02-hetzner-cloud-price-calc]] y [[2026-12-02-hetzner-cloud-shared-dedicated]].

2. **2026-12-02-hetzner-cloud-price-calc** - Hetzner proporciona calculadora de precios y es Made in Germany, GDPR-compliante, ofreciendo características como networks, API y apps de un clic para gestión intuitiva de servidores. Enlaces a [[2026-12-02-hetzner-cloud-affordable]] y [[2026-12-02-hetzner-cloud-shared-dedicated]].

3. **2026-12-02-hetzner-cloud-shared-dedicated** - Hetzner Cloud divide recursos en Shared (uso variable, desarrollo/testing) y Dedicated (rendimiento sin compartir, producción de alto tráfico) con casos de uso fundamentalmente diferentes. Enlaces a [[2026-12-02-hetzner-cloud-affordable]] y [[2026-12-02-hetzner-cloud-price-calc]].

4. **2026-12-02-hetzner-cloud-cost-optimized** - Planes Cost-optimized de Hetzner Cloud son extremadamente rentables, perfectos para entornos de prueba con bajo uso de CPU y tráfico medio, comenzando desde €0.00/mes o €5.99/mes excl. VAT. **Bloque [FRICTION] añadido** apuntando a [[2026-1109-hetzner-cost-optimized-plan]]: existiendo atom indica que los planes Cost-Optimized comienzan en €5.99/mes (ex-VAT), mientras que este nuevo átomo afirma que empiezan desde €0.00/mes. Ambos no pueden ser completamente correctos. Marcado para juicio humano, no auto-resuelto. Enlaces a [[2026-12-02-hetzner-cloud-affordable]] y [[2026-12-02-hetzner-cloud-shared-dedicated]].

5. **2026-12-02-hetzner-cloud-regular-performance** - Planes Regular Performance de Hetzner Cloud ofrecen la mejor relación precio-rendimiento con bajo a medio uso de CPU y tráfico medio, comenzando desde €5.49/mes excl. VAT, optimizados para aplicaciones empresariales generales. Enlaces a [[2026-12-02-hetzner-cloud-affordable]] y [[2026-12-02-hetzner-cloud-shared-dedicated]].

6. **2026-12-02-hetzner-cloud-dedicated-resources** - Planos Dedicated Resources de Hetzner Cloud asignan vCPUs dedicados a tu proyecto, garantizando rendimiento sin compartir y recursos altamente predecibles, ideales para aplicaciones empresariales de alta producción como webs de alto tráfico, bases de datos grandes, servidores de juegos, machine learning o procesamiento de grandes volúmenes de datos. Enlaces a [[2026-12-02-hetzner-cloud-affordable]] y [[2026-12-02-hetzner-cloud-shared-dedicated]].

7. **2026-12-02-hetzner-cloud-traffic** - Hetzner Cloud incluye generosas allowances de tráfico (20TB inclusivas) con precios muy bajos por datos adicionales, subastando a AWS, Azure y Google que pueden costar €1,317-€1,597/mes por tráfico equivalente. Enlaces a [[2026-12-02-hetzner-cloud-affordable]] y [[2026-12-02-hetzner-cloud-shared-dedicated]].

## Captura movida
- `0-raw/2026-12-02-hetzner-cloud.md` → `0-raw/archive/2026-12-02-hetzner-cloud.md`

## Observaciones
- Los 7 átomos cubren las principales dimensiones del pricing de Hetzner: asequibilidad, cálculo de precios, shared vs dedicated, cost-optimized, performance regular, recursos dedicados, y costes de tráfico.
- Se añadió bloque [FRICTION] al átomo de cost-optimized por contradicción con [[2026-1109-hetzner-cost-optimized-plan]] respecto al precio de entrada (€0.00 vs €5.99).
- Todos los átomos siguen el formato estándar: YAML frontmatter con id/type/certainty/sources/links, Claim y Why It Matters.
- Los enlaces wikilink entre átomos hoy cumplen la regla de al menos 2 enlaces por átomo.