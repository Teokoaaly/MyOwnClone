---
id: 2026-1107-auth0-faq-key-answers
type: atom
certainty: solid
sources: [sources/2026-11-07-auth0-pricing.md]
links: ["[[2026-1101-auth0-plan-free-25000-mau-sin-tarjeta]]", "[[2026-1104-auth0-el-render-completo-confirma-que-35-y-240-son-b2c-y-150-800-son-b2b]]"]
---

## Claim

La sección de **Preguntas Frecuentes** de la página de pricing de Auth0 captura las siguientes preguntas y respuestas relevantes:

1. **Dar de baja Auth0**: Los datos son seguros mientras se almacena en los servidores. Para exportar, diríbase al Dashboard de Auth0 → extensiones → "User Import/Export" y habilite la extensión.

2. **Superar los 25,000 MAU del plan Free**: Sí, al pasar los 25,000 usuarios, es necesario seleccionar un plan de pago con un quota de MAU mayor. Los planes pagos permiten elegir un número personalizado de usuarios, desde 1,000 hasta 100,000 o más.

3. **Modelos de despliegue**: Auth0 puede ejecutarse como serviciothird-party en la nube pública de Auth0 (multi-tenant compartido) o en un despliegue privado aislado. Los cuatro tipos son: Public Cloud, Private Cloud Basic, Private Cloud Performance (RPS 500, upgrade control, load testing, GEO-HA add-on), y Private Cloud Performance Plus (RPS 1,500).

4. **Uptime de Auth0**: Los sistemas tienen más de 99.99% de uptime mensual para la mayoría de regiones. El estado y figuras de uptime actuales y pasados están disponibles en las páginas de status y uptime.

5. **Duración del trial**: El período de trial dura 22 días. Después, el plan Free se activa automáticamente.

6. **Programa para startups**: Sí, Auth0 y su red de socios quieren ver éxito. El plan incluye 100,000 MAUs externos mensuales, Identity Providers empresariales, MFA Pro y protección de contraseñas, SSO para el Dashboard de Auth0 gratis por un año completo. También se pueden aplicar hasta $5,000 en créditos de AWS. Requisitos y aplicación aquí.

7. **Programa para nonprofits**: Con el programa de Impacto Social, los planes pagos son elegibles para descuento. Solicite la hoja de beneficios y precios de Nonprofit y Good, que incluye criterios y pasos de validación.

## Why It Matters

Estas respuestas del FAQ son la fuente primaria para operaciones comunes del vault: saber cómo exportar datos, cuándo es necesario actualizar el plan, qué opciones de despliegue existen, y qué programas de asistencia están disponibles. Tener estas respuestas documentadas como átomos con fuente primaria evita tener que buscar en la página cada vez que surge la pregunta.

## [FRICTION]

> La sección FAQ (líneas 116-151) de esta captura proporciona respuestas literales. La fricción documentada incluye: **(a)** el umbral de 25,000 MAU que fuerza el upgrade a paid plan (Pregunta 2), **(b)** la diferencia entre trial de 22 días y activation automática del Free Plan (Pregunta 4), y **(c)** la necesidad de solicitar en lugar de inscribirse directamente para los programas de startups/nonprofits (Preguntas 6-7). La regla operativa que surge es: cualquier átomo que cite estos términos debe enlazar a este átomo [[2026-1107-auth0-faq-key-answers]] como fuente autorizada, a menos que ya tenga una fuente primaria mejor.

## Nota de verificación

Las siete preguntas y respuestas se extraen literalmente de la sección "Frequently asked questions" (líneas 116-151) de `sources/2026-11-07-auth0-pricing.md`. El umbral de 25,000 MAU y las opciones de MAU personalizada en planes pagos se cruzan con la FAQ de la captura del 11-01 ([[2026-1101-auth0-plan-free-25000-mau-sin-tarjeta]]) y la captura del 11-03.