---
url: https://www.digitalocean.com/pricing/droplets
captured: 2026-12-04
word_count: 18234
status: raw
---
# Simple, predictable pricing for virtual machines

Manage your budget with our monthly caps or usage-based pricing options.

## Droplets

Effective January 1, 2026, we're moving to per-second billing (with a minimum charge of 60 seconds or $0.01, whichever is higher) for Droplets. This offers truly granular cost control, drastically reducing spending on short-lived workloads like running batch jobs and automated testing.

### Basic Droplets

| Memory | vCPU | Transfer | SSD | $/hr | $/mo |
|---|---|---|---|---|---|
| 512 MiB | 1 vCPU | 500 GiB | 10 GiB | $0.00595 | $4.00 |
| 1 GiB | 1 vCPU | 1,000 GiB | 25 GiB | $0.00893 | $6.00 |
| 2 GiB | 1 vCPU | 2,000 GiB | 50 GiB | $0.01786 | $12.00 |
| 2 GiB | 2 vCPUs | 3,000 GiB | 60 GiB | $0.02679 | $18.00 |
| 4 GiB | 2 vCPUs | 4,000 GiB | 80 GiB | $0.03571 | $24.00 |
| 8 GiB | 4 vCPUs | 5,000 GiB | 160 GiB | $0.07143 | $48.00 |
| 16 GiB | 8 vCPUs | 6,000 GiB | 320 GiB | $0.14286 | $96.00 |

### CPU-Optimized Droplets

| Memory | vCPU | Transfer | SSD Variant | SSD | $/hr | $/mo |
|---|---|---|---|---|---|---|
| 4 GiB | 2 vCPUs | 4,000 GiB | 1x | 25 GiB | $0.06250 | $42.00 |
| 8 GiB | 4 vCPUs | 5,000 GiB | 1x | 50 GiB | $0.12500 | $84.00 |
| 16 GiB | 8 vCPUs | 6,000 GiB | 1x | 100 GiB | $0.25000 | $168.00 |
| 32 GiB | 16 vCPUs | 7,000 GiB | 1x | 200 GiB | $0.50000 | $336.00 |
| 64 GiB | 32 vCPUs | 9,000 GiB | 1x | 400 GiB | $1.00000 | $672.00 |
| 96 GiB | 48 vCPUs | 11,000 GiB | 1x | 600 GiB | $1.50000 | $1,008.00 |

### General Purpose Droplets

| Memory | vCPU | Transfer | SSD Variant | SSD | $/hr | $/mo |
|---|---|---|---|---|---|---|
| 8 GiB | 2 vCPUs | 4,000 GiB | 1x | 25 GiB | $0.09375 | $63.00 |
| 16 GiB | 4 vCPUs | 5,000 GiB | 1x | 50 GiB | $0.18750 | $126.00 |
| 32 GiB | 8 vCPUs | 6,000 GiB | 1x | 100 GiB | $0.37500 | $252.00 |
| 64 GiB | 16 vCPUs | 7,000 GiB | 1x | 200 GiB | $0.75000 | $504.00 |
| 128 GiB | 32 vCPUs | 8,000 GiB | 1x | 400 GiB | $1.50000 | $1,008.00 |
| 160 GiB | 40 vCPUs | 9,000 GiB | 1x | 500 GiB | $1.87500 | $1,260.00 |

### Memory-Optimized Droplets

| Memory | vCPU | Transfer | SSD Variant | SSD | $/hr | $/mo |
|---|---|---|---|---|---|---|
| 16 GiB | 2 vCPUs | 4,000 GiB | 1x | 50 GiB | $0.12500 | $84.00 |
| 32 GiB | 4 vCPUs | 6,000 GiB | 1x | 100 GiB | $0.25000 | $168.00 |
| 64 GiB | 8 vCPUs | 7,000 GiB | 1x | 200 GiB | $0.50000 | $336.00 |
| 128 GiB | 16 vCPUs | 8,000 GiB | 1x | 400 GiB | $1.00000 | $672.00 |
| 192 GiB | 24 vCPUs | 9,000 GiB | 1x | 600 GiB | $1.50000 | $1,008.00 |
| 256 GiB | 32 vCPUs | 10,000 GiB | 1x | 800 GiB | $2.00000 | $1,344.00 |

### Storage-Optimized Droplets

| Memory | vCPU | Transfer | SSD Variant | SSD | $/hr | $/mo |
|---|---|---|---|---|---|---|
| 16 GiB | 2 vCPUs | 4,000 GiB | 1x | 300 GiB | $0.19494 | $131.00 |
| 32 GiB | 4 vCPUs | 6,000 GiB | 1x | 600 GiB | $0.38988 | $262.00 |
| 64 GiB | 8 vCPUs | 7,000 GiB | 1x | 1,170 GiB | $0.77976 | $524.00 |
| 128 GiB | 16 vCPUs | 8,000 GiB | 1x | 2,340 GiB | $1.55952 | $1,048.00 |
| 192 GiB | 24 vCPUs | 9,000 GiB | 1x | 3,520 GiB | $2.33929 | $1,572.00 |
| 256 GiB | 32 vCPUs | 10,000 GiB | 1x | 4,690 GiB | $3.11905 | $2,096.00 |

### v5 Droplets

Workload-optimized compute, powered by 5th Gen AMD EPYCTM processors.

Purpose built to deliver higher performance for demanding workloads such as compute-intensive video/audio transcoding, agentic platforms, AI/ML tools, and high-traffic distributed applications.

### Designed for these common workloads

Below are examples of common workload patterns and a recommended starting configuration for each.

Shared v5 Droplets are designed for bursty, variable work that doesn't need guaranteed access to a dedicated core at all times, so you pay only for the compute you need. General Purpose v5 Droplets provide guaranteed, dedicated CPU, with memory ratios from 2x to 8x per vCPU.

Can I be notified if my bill exceeds a threshold? Yes, you can set up billing alerts and we will email you if the monthly spending exceeds an amount you specify.

How does the $5 free credit work? Your card will be charged only after you have utilized the free credits or after the credit expiration period.

What's the price for the Marketplace 1-Click Apps? We charge you for the underlying compute on which the 1-Click Apps runs.

How do I remove my card from the account? To remove a saved payment method, visit the products billing page and click the ... menu of the payment method, then click Delete.

Can I prepay for my resources? If you are interested in prepayment for resources, contact our experts.

Can I have a refund? We do not offer refunds. If there are extenuating circumstances, contact support.

## Still have questions?

Have a complex setup or additional questions around pricing? Contact our sales team to get more information on DigitalOcean pricing.

## Start building today

From GPU-powered inference and Kubernetes to managed databases and storage, get everything you need to build, scale, and deploy intelligent applications.

Sign up