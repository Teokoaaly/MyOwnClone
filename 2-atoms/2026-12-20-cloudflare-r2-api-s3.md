---
id: 2026-12-20-cloudflare-r2-api-s3
type: atom
certainty: solid
sources: [sources/2026-12-20-cloudflare-r2-egress-free-object-storage-4.md]
links: ["[[2026-12-08-r2-ia-datasets]]", "[[2026-12-13-cloudflare-r2-data-catalog]]"]
---

## Claim
R2 provides S3-compatible APIs for object storage operations.

## Why It Matters
S3 compatibility lowers the barrier to entry — existing tooling (boto3, PIL, OpenCV, rsync) works without modification. Combined with no egress fees, this makes R2 practical for AI datasets and edge processing workflows that need to move data in and out of storage frequently.

## Links
- [[2026-12-08-r2-ia-datasets]]: Documents R2 as ideal for AI datasets, explicitly noting the S3-compatible API.
- [[2026-12-13-cloudflare-r2-data-catalog]]: Confirms R2's Data Catalog Iceberg-compatible API extends the S3 compatibility model.