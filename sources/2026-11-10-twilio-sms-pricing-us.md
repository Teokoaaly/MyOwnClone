---
url: https://www.twilio.com/en-us/sms/pricing/us
captured: 2026-11-10
word_count: 3500
status: raw
---
# SMS Pricing in United States for Text Messaging | Twilio

# Transparent, scalable, usage-based pricing for Twilio SMS and RCS

Only pay for what you use. Don't get stalled by contracts, capacity planning, and rigid price models.

Start building with SMS and RCS quickly. No credit card required.

## SMS/MMS Pricing

SMS pricing is based on the destination and type of message you're sending, as well as the carrier to which the SMS is being sent. Pay-as-you-go pricing gives you control over your messaging costs, with discounts as you scale.

### United States

| Phone number type | SMS Outbound* | SMS Inbound* | MMS Outbound* | MMS Inbound* |
|---|---|---|---|---|
| Long codes | $0.0083 | $0.0083 | $0.022 | $0.0165 |
| Toll-free | $0.0083 | $0.0083 | $0.022 | $0.02 |
| Short codes | $0.0083 | $0.0083 | $0.022 | $0.0165 |

* Text messages are charged per segment. Carrier fees may apply.

### RCS Pricing

RCS pricing is based on the destination and type of message you're sending. Pay-as-you-go pricing gives you control over your messaging costs.

| Sender type | RCS Rich Outbound* | RCS Rich Inbound* | RCS Rich Media Outbound* | RCS Rich Media Inbound* |
|---|---|---|---|---|
| RCS Sender | $0.0083 | $0.0083 | $0.022 | $0.0165 |

* RCS Rich text messages are charged per segment and RCS Rich Media is charged per message. Carrier fees may apply.

### Features

| Feature | SMS Outbound* |
|---|---|
| Engagement Suite (link shortening/click tracking and message scheduling) | $0.015 (first 1,000 free monthly) |
| Compliance Toolkit (use AI to proactively address possible non-compliant SMS) | $0.015 |

### Carrier fees

Additional carrier fees per message that are automatically applied based on the end-user's destination and carrier.

#### Long code carrier fees

| Carrier | SMS Outbound* | SMS Inbound* | MMS Outbound* | MMS Inbound* |
|---|---|---|---|---|
| AT&T | $0.0035 | $0.0035 | $0.009 | $0.009 |
| T-Mobile | $0.0045 | $0.0025 | $0.01 | $0.01 |
| Verizon | $0.005 | - | $0.007 | - |
| US Cellular | $0.005 | $0.0025 | $0.01 | $0.01 |
| All other carriers | $0.0042 | - | $0.01 | - |

#### Toll-free carrier fees

| Carrier | SMS Outbound* | SMS Inbound* | MMS Outbound* | MMS Inbound* |
|---|---|---|---|---|
| AT&T | $0.0035 | $0.0035 | $0.009 | $0.009 |
| T-Mobile | $0.0045 | $0.0025 | $0.01 | $0.01 |
| Verizon | $0.005 | - | $0.007 | - |
| US Cellular | $0.0045 | $0.0025 | $0.01 | $0.01 |
| All other carriers | $0.0042 | - | $0.01 | - |

#### Short code carrier fees

| Carrier | SMS Outbound* | SMS Inbound* | MMS Outbound* | MMS Inbound* |
|---|---|---|---|---|
| AT&T | $0.0035 | $0.0035 | $0.009 | $0.009 |
| T-Mobile | $0.0045 | $0.0025 | $0.01 | $0.01 |
| Verizon | $0.005 | - | $0.007 | - |
| US Cellular | $0.0045 | - | $0.01 | $0.01 |
| Other - Group A | $0.0025 | - | - | - |
| Other - Group B | $0.0042 | - | - | - |

#### Group A carriers: GoTextMe, Altice (CSC Wireless), Enflick (TextNow), Bandwidth, Aerialink, Zip Whip Non Toll-Free, Brightlink, Triangle, United Tel Assn, Digital Comm Consulting (OTZ Telecom), Bluegrass Wireless, Commnet Wireless, Sagebrush Cellular, Indigo Wireless, Telnyx LLC, Chariton Valley Tel. Co., Uintah Basin Electronic Telecom, Panhandle Telecom, Appalachian Wireless, Pioneer Cellular, Cellularone NE Arizona

#### Group B carriers: Dish Network, RINA (Rural Independent Network Association), James Valley Wireless, Pine Belt Tel Co, Standing Rock Telecom, New Cell, Inland Tel Co, Cell One MTPCS LLC, Viaero Wireless, Panhandle Telecom, Northwest Missouri Cellular, GCI Communication, Illinois Valley Cellular, West Central Cellular, Carolina West Wireless, Nex-Tech Wireless, Thumb Cellular, Crossville Tel Co, Union Telephone Company, NewCore Wireless, Alaska Wireless, ASTAC Wireless, Southern Communication Services, Chat Mobility, STRATA, Pine Cellular Phones

### Phone number pricing

| Phone number type | Twilio leased Cost per month | Bring your own Cost per month |
|---|---|---|
| Long codes | $1.15 | $0.50 |
| Toll-free | $2.15 | $0.50 |
| Random short code | $1000 (billed quarterly, requires one-time setup fee) | - |
| Vanity short code | $1500 (billed quarterly, requires one-time setup fee) | $500 (billed quarterly, requires one-time setup fee) |

* All MMS-enabled Short Codes have a $500 one-time fee charged at time of purchase.

### How does pricing differ for sending MMS compared to standard SMS?

SMS is billed per 160-character segment. MMS is billed at a flat rate that allows for media attachments (up to 5 MB) and up to 1,600 characters of text without triggering multi-segment billing. Outbound MMS in the US costs $0.022 per message across long codes, toll-free, and short codes. Inbound MMS costs $0.0165 per message for long codes and short codes, and $0.02 per message for toll-free numbers. Additional carrier fees may apply.

### How do US carrier passthrough fees and A2P 10DLC registration fees work?

US mobile carriers apply additional per-message carrier fees automatically based on the destination network (for example, AT&T charges $0.0035 for outbound SMS, while T-Mobile charges $0.0045). Additionally, US A2P 10DLC and RCS senders are subject to carrier registration onboarding fees. Twilio passes the fees through so you know exactly what you're paying, without increasing the price charged by the carriers.

### Does Twilio offer volume discounts for high-volume US SMS senders?

Yes. Twilio uses pay-as-you-go pricing that gives you control over messaging costs. Work with your Twilio account team to discuss volume discounts as your messaging volume scales.

### Are there additional costs for optional SMS features or failed messages?

Yes. Optional features are billed as add-ons: the Engagement Suite (link shortening, click tracking, and scheduling) costs $0.015 per outbound SMS (with the first 1,000 free monthly), and the Compliance Toolkit costs $0.015 per outbound SMS. A processing fee of $0.001 is applied per message that terminates in a "Failed" status.

---