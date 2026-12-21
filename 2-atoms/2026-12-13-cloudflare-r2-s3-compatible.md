---
id: 2026-12-13-cloudflare-r2-s3-compatible
type: atom
certainty: solid
sources: [0-raw/archive/2026-12-13-cloudflare-r2.md]
links: ["[[2026-1031-r2-api-compatible-s3-cambio-de-endpoint]]", "[[2026-12-08-r2-s3-compatible]]"]
---

## Claim
R2 expone API compatible con S3: se puede cambiar el endpoint y conservar herramientas, SDKs y pipelines existentes sin reescribir código.

## Why It Matters
La compatibilidad S3 convierte R2 en un drop-in replacement y hace que la migración no dependa de reescribir código de aplicación. En un stack como MyOwnClone (Flask + Next.js) donde los artefactos se sirven desde object storage con SDKs estándar, se puede cambiar el endpoint a R2 y mantener la funcionalidad completa. Consecuencia económica: al poder mover el storage entre proveedores sin tocar la aplicación, el coste de almacenamiento pasa a ser una variable de negociación continua, no un compromiso de arquitectura.

## [FRICTION]
> [[2026-1031-r2-api-compatible-s3-cambio-de-endpoint]] afirma que "Cloudflare R2 expone una API compatible con S3, de modo que se migra cambiando el endpoint". Esta nota presiona esa creencia desde el lado de la migración: el ejemplo oficial usa boto3 con endpoint_url, aws_access_key_id y aws_secret_access_key. Ambas pueden ser ciertas: la API S3-compatible de R2 permite la migración cambiando el endpoint, pero el ejemplo concreto de boto3 requiere credenciales y configuración específicas que pueden diferir de la configuración estándar de S3. La captura del 2026-10-31 documenta el patrón de cambio de endpoint, y la captura del 2026-12-13 confirma que esta capability se mantiene. Ambas afirmaciones son compatibles: el patrón de cambio de endpoint es real y se mantiene a través del tiempo.