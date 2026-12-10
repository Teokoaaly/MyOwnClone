---
id: 2026-12-09-us-phone-number-rental
type: atom
certainty: solid
sources: [sources/2026-12-09-us.md]
links: ["[[2026-1022-costes-por-categoria-tenant]]", "[[2026-1022-platform-admin-tenants-costes-mrr]]"]
---
## Claim
Twilio-leased phone numbers carry monthly rental: Long codes $1.15, Toll-free $2.15, Random short code $1000 quarterly ($333.33/month equivalent), Vanity short code $1500 quarterly ($500/month equivalent, billed quarterly). Bring-your-own-number (BYON) reduces cost to $0.50 monthly for long codes and toll-free numbers. All MMS-enabled short codes have a $500 one-time fee at purchase.

## Why It Matters
Phone number rental is fixed overhead independent of message volume. For low-volume senders (under 1,000 messages/month), the $1.15/month long code rental is negligible compared to per-message costs. For high-volume senders, the choice between Twilio-leased and BYON matters: BYON at $0.50 saves 57% vs. $1.15, but requires existing phone number infrastructure. Short codes at $333-$500/month rental are only justifiable at very high volumes (10K+ messages/month) where the per-message rate advantage offsets the steep rental overhead. The one-time $500 MMS fee on short codes is an additional upfront cost often overlooked in initial budgeting.

## [FRICTION]
> [[2026-12-09-us-sms-phone-numbers]] establishes that short codes cost $1000/quarter ($333/month) rental. [[2026-12-09-us-volume-discounts]] notes enterprise discounts reduce the base $0.0083/segment rate but cannot touch the fixed rental costs. A sender at 10,000 messages/month on long codes pays $1.15 rental + $83 (10K × $0.0083) + carrier fees (~$45-62) = ~$140/month total. The same volume on BYON long codes pays $0.50 rental + $83 + carrier fees = ~$138/month — savings are modest ($2/month) because the per-message cost dominates. At 100,000 messages/month, long codes total $1.15 + $830 + carrier fees = ~$835/month, while BYON saves $62/month ($0.65 difference). The friction is that BYON savings shrink as volume increases because the fixed rental differential ($0.65/month) is overwhelmed by the volume-independent per-message costs that are identical regardless of leased vs. BYON.