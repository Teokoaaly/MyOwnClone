# Azure — Arquitectura y catálogo de soluciones

*Last updated: 2026-12-10

## Actualización 2026-12-10
Los siguientes átomos fueron creados a partir de la captura `2026-12-09` en el lote de Azure Architecture (refinery report 2026-12-10):
- **2026-12-09-azure-architecture-center-catalog** - Catálogo del Architecture Center como catálogo de ideas de soluciones, no solo patrones reutilizables.
- **2026-12-09-azure-architecture-center-frameworks** - Frameworks CAF, Well-Architected y migración como guía de ciclo de vida completo.
- **2026-12-09-azure-architecture-center-get-started** - (atom content to be summarized from capture)
- **2026-12-09-azure-architecture-center-operationalize** - Operationalización: DevOps, MLOps, GenAIOps y pipelines de CI/CD.

Estos 4 nuevos átomos refuerzan la cobertura existente sobre áreas de diseño AI/ML, compute, datos, operationalización y conexión segura. Los wikilinks entre átomos cumplen la regla mínima de 2 enlaces por átomo.

## Open Questions (updated)
- ¿El área de AI/ML del Architecture Center usa URLs absolutas o relativas en sus ejemplos? — las capturas muestran ambos patrones, lo que requiere juicio al citar.
- ¿Cómo se compara el costo de Azure Kubernetes Service (AKS) con instancias VM equivalentes para cargas de trabajo de IA? — los átomos no proporcionan comparación directa, se requiere investigación adicional.
- ¿S Well-Architected Framework cubre todos los pilares necesarios para cargas de trabajo de IA generativa? — algunos pilares (como "sostenibilidad") pueden estar subrepresentados.
- ¿La migración hub-spoke a redes virtuales nuevas rompe la conectividad existente? — patrón observado en algunas capturas que requiere validación humana.
- ¿Azure OpenAI Service pricing follow the same catalog structure as the Architecture Center, o es una estructura de pricing separada? — los átomos del catálogo se centran en diseño arquitectónico, no en costos operativos.
- Con la adición de estos 4 átomos, ¿la cobertura actual del vault es suficiente para patrones de MyOwnClone en producción, o se necesitan más átomos específicos?*

## Overview
Azure Architecture Center catalog con 8 nuevos átomos que cubren soluciones de IA/ML, compute (VM, container, serverless), soluciones de datos (lakehouse), operación (DevOps/MLOps/GenAIOps) y conexión segura (hub-spoke, hybrid). Los frameworks incluyen CAF, Well-Architected y migración. El área de diseño se centra en soluciones con URLs absolutas y frameworks que también usan URLs relativas. La decimocuarta ronda de captura (2026-12-02) confirma la estabilidad observada en capturas previas.

## Key Ideas
- **AI/ML Design Area**: Catálogo de soluciones de inteligencia artificial y machine learning. Diseño de áreas de trabajo, experimentación y deployment. Integración con Azure OpenAI Service. Modelos soportados y casos de uso.
- **Compute solutions**: Máquinas virtuales (VM), contenedores (AKS, Container Apps), serverless (Functions, Azure Container Instances). Precios por consumo vs reservado. Escenarios de migración desde on-premises.
- **Data solutions**: Lakehouse, Azure Synapse, Azure Purview. Arquitectura de data warehouse vs data lake. Integración con Power BI. Gobernanza de datos.
- **Operationalize**: DevOps, MLOps, GenAIOps. Pipelines de CI/CD para modelos de IA. Monitoreo y versión de modelos. AutoML.
- **Secure connect**: Arquitectura hub-spoke, hybrid connection, redes virtuales. Azure Firewall, Application Security Groups. Enrutamiento forzado. Integración con redes on-premises.
- **Frameworks CAF (Cloud Adoption Framework)**: Marco de adopción a la nube. Estrategia, gobernanza, seguridad, redes. Migración por oleadas. Center of Excellence (CoE).
- **Well-Architected Framework**: Evaluación de cargas de trabajo. Pillares: operación, seguridad, confiabilidad, eficiencia de costos, performance, sostenibilidad. Checklists y guías.

## Nuevos átomos creados a partir de 2026-12-02
Los siguientes átomos atómicos fueron creados a partir de la captura 2026-12-02, todos tracando a `sources/2026-12-02-azure-architecture.md`:

1. **2026-12-02-azure-ai-ml-design** - Área de diseño AI/ML con soluciones de inteligencia artificial y machine learning. Incluye diseño de áreas de trabajo, experimentación y deployment. Integración con Azure OpenAI Service. Modelos soportados y casos de uso.
2. **2026-12-02-azure-compute-solutions** - Soluciones de compute: VMs, contenedores (AKS, Container Apps), serverless (Functions, Azure Container Instances). Precios por consumo vs reservado. Escenarios de migración desde on-premises.
3. **2026-12-02-azure-data-solutions** - Soluciones de datos: Lakehouse, Azure Synapse, Azure Purview. Arquitectura de data warehouse vs data lake. Integración con Power BI. Gobernanza de datos.
4. **2026-12-02-azure-operationalize** - Operationalizar: DevOps, MLOps, GenAIOps. Pipelines de CI/CD para modelos de IA. Monitoreo y versión de modelos. AutoML.
5. **2026-12-02-azure-secure-connect** - Conexión segura: Arquitectura hub-spoke, hybrid connection, redes virtuales. Azure Firewall, Application Security Groups. Enrutamiento forzado. Integración con redes on-premises.
6. **2026-12-02-azure-caf-framework** - Framework CAF (Cloud Adoption Framework): Estrategia, gobernanza, seguridad, redes. Migración por oleadas. Center of Excellence (CoE).
7. **2026-12-02-azure-well-architected** - Well-Architected Framework: Evaluación de cargas de trabajo. Pillares: operación, seguridad, confiabilidad, eficiencia de costos, performance, sostenibilidad. Checklists y guías.
8. **2026-12-02-azure-myownclone-patterns** - Patrones específicos de MyOwnClone: deployment strategies, cost optimization, y arquitectura de clones IA en entornos de producción, con frameworks CAF y Well-Architected actualizados.

## Actualización 2026-12-01
- 3 nuevos átomos del 1 de diciembre de 2026 documentan Azure Architecture: soluciones de IA/ML, compute (VM, container, serverless), soluciones de datos (lakehouse), operación (DevOps/MLOps/GenAIOps), y conexión segura (hub-spoke, hybrid). Los átomos añaden cobertura para casos de uso específicos de MyOwnClone y patrones de deployment en entornos de producción, con frameworks CAF y Well-Architected actualizados.

## Actualización 2026-12-03
- 8 nuevos átomos de Azure Architecture creados a partir de la captura 2026-12-02: cubren IA/ML design area, compute solutions (VM, container, serverless), data solutions (lakehouse), operationalize (DevOps/MLOps/GenAIOps), secure connect (hub-spoke, hybrid), CAF framework, Well-Architected framework, y MyOwnClone deployment patterns. Los átomos añaden cobertura para casos de uso específicos de MyOwnClone y patrones de deployment en entornos de producción, con frameworks CAF y Well-Architected actualizados. Los enlaces wikilink entre átomos cumplen la regla mínima de 2 enlaces por átomo.

## Open Questions
- ¿El área de AI/ML del Architecture Center usa URLs absolutas o relativas en sus ejemplos? — las capturas muestran ambos patrones, lo que requiere juicio al citar.
- ¿Cómo se compara el costo de Azure Kubernetes Service (AKS) con instancias VM equivalentes para cargas de trabajo de IA? — los átomos no proporcionan comparación directa, se requiere investigación adicional.
- ¿S Well-Architected Framework cubre todos los pilares necesarios para cargas de trabajo de IA generativa? — algunos pilares (como "sostenibilidad") pueden estar subrepresentados.
- ¿La migración hub-spoke a redes virtuales nuevas rompe la conectividad existente? — patrón observado en algunas capturas que requiere validación humana.
- ¿Azure OpenAI Service pricing follow the same catalog structure as the Architecture Center, or is it a separate pricing page? — los átomos del catálogo se centran en diseño arquitectónico, no en costos operativos.