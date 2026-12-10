---
id: 2026-12-07-digitalocean-precio-mensual-672-horas
type: atom
certainty: solid
sources: [sources/2026-12-07-digitalocean-droplets-pricing.md]
links: ["[[2026-1101-digitalocean-el-precio-mensual-es-exactamente-672-horas-de-tarifa-horaria]]", "[[2026-1101-digitalocean-facturacion-por-segundo-con-minimo-de-60-segundos]]"]
---

## Claim
En la tabla Basic, **el precio mensual es exactamente 672 horas de la tarifa horaria**: $0.00595/h × 672 h = $3,998 ≈ **$4.00**; $0.00893 × 672 = **$6,00**; $0.01786 × 672 = **$12,00**; $0.02679 × 672 = **$18,00**; $0.03571 × 672 = **$24,00**; $0.07143 × 672 = **$48,00**; $0.14286 × 672 = **$96,00**. La relación se repite exacta en las demás familias (p. ej. CPU-Optimized: $0.06250 × 672 = **$42,00**; Storage-Optimized: $0.19494 × 672 = **$131,00**). 672 h son **28 días**: frente a un mes de 720 h, el techo mensual equivale a un **descuento efectivo del 6,67 %**.

## Why It Matters
Da al vault una medida comparable para el eje "precio por hora vs precio mensual", que hasta ahora solo tenía resuelto en Hetzner con un suelo de $0,0096/h. En DigitalOcean el mes comprometido no es un descuento comercial sino un **techo aritmético**: la página lo dice literalmente ("Bundled Plans have a monthly cap, so you'll never pay more than the flat monthly price for that plan"), así que un Droplet encendido 24/7 durante 30 días cuesta un 6,67 % más que el precio mensual si se factura por hora. La consecuencia práctica para el presupuesto de ≤ €4/mes es que **el compromiso mensual es gratis**: no hay penalización por reserva previa, y por tanto la única variable de decisión es qué plan se enciende, no cómo se factura. Es además la forma más limpia de leer el "descuento" que el vault encuentra en otras ofertas anuales prepagadas (LowEndBox, BuyVM), donde el descuento sí cuesta meses de compromiso anticipado: aquí el descuento se cobra en forma de **tiempo de permanencia en el plan**.

## [FRICTION]
> [[2026-1101-digitalocean-el-precio-mensual-es-exactamente-672-horas-de-tarifa-horaria]] describe la relación $precio_mensual = $tarifa_horaria × 672 verificada en 31 filas de 5 tablas con capturas del 10-31, 11-01, 11-02 y 11-03. Esta captura del 12-07 refuerza la misma relación en las tablas Basic con los mismos valores idénticos. La atribución del descuento a "28 días" sigue siendo inferencia de este átomo: la fuente no enuncia ni el 672 ni el 6,67 % en ningún punto, y esta captura no añade ninguna frase que lo confirme. La igualdad se sostiene por verificación consecutiva pero la atribución del descuento a "28 días" sigue siendo una inferencia del átomo, no una frase del proveedor.

---