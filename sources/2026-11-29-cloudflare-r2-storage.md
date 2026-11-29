---
url: https://www.cloudflare.com/developer-platform/products/r2/
captured: 2026-11-29
word_count: 2456
status: raw
---

# Cloudflare R2 - Egress-Free Object Storage

## Scalable, durable, affordable object storage

### Build stateful applications that read and write data globally, integrate directly with Workers, and scale without infrastructure overhead or surprise storage costs.

#### Key benefits

- **Near-infinite scale**: Access data from anywhere, create millions of buckets, write as much data as needed
- **Sleep better**: No egress charges — R2 doesn't charge for egress
- **S3-compatible APIs**: Use existing tools without a rewrite
- **Progressive migration**: R2 can sit in front of legacy object storage provider and progressively copy objects as requested
- **R2 Data Catalog**: Iceberg-compatible data catalog with SQL data warehouse query support

#### Use cases

- Store application data without egregious egress fees
- Store AI datasets and model artifacts without transfer fees
- Break free from cloud vendor lock-in — access from any cloud provider
- Migration without risk: Configure R2 to pull objects from existing provider as requested

#### Drop-in replacement for existing S3 workflows

```python
import boto3
s3 = boto3.resource('s3', 
    endpoint_url='https://{your-account-id}.r2.cloudflarestorage.com',
    aws_access_key_id='{access_key_id}',
    aws_secret_access_key='{access_key_secret}')
```

```javascript
export default {
  async fetch(request, env) {
    let key = new URL(request.url).searchParams.get('key');
    // Write an object to R2 directly
    await env.MY_BUCKET.put(key, request.body);
    // Fetch an object using the Workers API
    const object = await env.MY_BUCKET.get(key);
    return new Response(object);
  },
}
```

#### Iceberg integration

```sql
INSTALL iceberg;
LOAD iceberg;
CREATE SECRET r2_secret (TYPE ICEBERG, TOKEN '<token>');
ATTACH '<warehouse_name>' AS prod_analytics_data (TYPE ICEBERG, ENDPOINT '<catalog_uri>');
SHOW ALL TABLES;
SELECT * FROM prod_analytics_data.default.user_events;
```

#### R2 Pricing

| Component | Free | Paid |
|---|---|---|
| **Standard Storage** | 10 GB-month | $0.015 / GB-month |
| **Standard Class A operations** | 1 million | $4.50 / million requests |
| **Standard Class B operations** | 10 million | $0.36 / million requests |
| **Infrequent Access Storage** | — | $0.01 / GB-month |
| **Infrequent Access Class A operations** | — | $9.00 / million requests |
| **Infrequent Access Class B operations** | — | $0.90 / million requests |
| **Infrequent Access Data Retrieval** | — | $0.01 / GB |

### Built on infrastructure powering 20% of the Internet

Enterprise-grade reliability, security, and performance are standard. Part of Cloudflare Workers platform.

### Get started

- [Start building for free](https://dash.cloudflare.com/sign-up)
- [View docs](https://developers.cloudflare.com/r2/)