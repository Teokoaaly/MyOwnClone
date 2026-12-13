# Scout Report — 2026-12-13

## URLs Attempted: 15

### Successfully Fetched (10)

| # | URL | Slug | Word Count |
|---|-----|------|------------|
| 1 | https://www.hetzner.com/cloud/ | hetzner-cloud | 1293 |
| 2 | https://www.digitalocean.com/pricing/droplets | digitalocean-pricing-droplets | 3341 |
| 3 | https://www.aiven.io/pricing | aiven-pricing | 2579 |
| 4 | https://www.backblaze.com/cloud-storage/pricing | backblaze-cloud-storage-pricing | 1231 |
| 5 | https://www.cloudflare.com/products/r2/ | cloudflare-r2 | 1280 |
| 6 | https://deepgram.com/pricing | deepgram-pricing | 1560 |
| 7 | https://www.assemblyai.com/pricing | assemblyai-pricing | 4906 |
| 8 | https://workos.com/pricing | workos-pricing | 1067 |
| 9 | https://auth0.com/pricing | auth0-pricing | 2526 |
| 10 | https://tailscale.com/docs | tailscale-docs | 358 |

### Unreachable: 5

| # | URL | Slug | Reason |
|---|-----|------|--------|
| 1 | https://www.twilio.com/en-us/sms/pricing | twilio-sms-pricing | Rate limit exceeded - scraping blocked |
| 2 | https://brightdata.com/pricing | brightdata-pricing | Rate limit exceeded - scraping blocked |
| 3 | https://clerk.com/pricing | clerk-pricing | Rate limit exceeded - scraping blocked |
| 4 | https://www.lambda.ai/pricing | lambda-ai-pricing | Rate limit exceeded - scraping blocked |
| 5 | https://learn.microsoft.com/en-us/azure/architecture/ | microsoft-azure-architecture | Rate limit exceeded - scraping blocked |

### Notes

- All pages were extracted using `web_extract` with full text preservation.
- Word counts are approximate (based on total clean characters / 5).
- Extracted text saved to `sources/2026-12-13-{slug}.md`.
- Pointer files created in `0-raw/2026-12-13-{slug}.md` for Refinery pickup.
- 5 URLs were marked [UNREACHABLE] due to rate limiting (Firecrawl API limits).
- The full extracted text for each successfully fetched page is also cached in `/home/haxth3/.hermes/cache/web/`.

### Human Attention

- Rate limiting blocked 5/15 URLs from the reading list. Consider:
  - Adding delays between requests or using a different scraping approach
  - These are all pricing pages behind anti-scraping measures
  - The Refinery will process the 10 successful sources at 3am
- No other issues requiring human attention.

--
Scout run completed: 2026-12-13 00:01 UTC
Total URLs: 15
Successful: 10
Unreachable: 5