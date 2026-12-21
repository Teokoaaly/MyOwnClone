---
id: 2026-12-20-hetzner-cloud-firewalls
type: atom
certainty: solid
sources: [sources/2026-12-20-cloud-hosting-provider-for-developers-teams.md]
links: ["[[2026-12-20-hetzner-cloud-networks]]", ["[[2026-12-20-hetzner-cloud-api-access]]"]]
---

## Claim

Hetzner's stateful firewalls enable easy infrastructure security without additional costs, blocking unwanted incoming and outgoing data traffic based on defined rules. Once configured, firewalls can be assigned to as many cloud servers as needed, providing consistent security policy across multiple instances.

## Why It Matters

Stateful firewalls provide a first line of defense against unauthorized access, complementing OS-level security and contributing to a defense-in-depth approach. The zero-cost inclusion of firewalls reduces the total cost of ownership compared to cloud providers that charge extra for firewall services, making it accessible for small teams and individual developers.

## Friction

> Firewall rules are defined at creation time and may require reconfiguration for dynamic workloads or scaling events. The centralized rule model may not express per-server or per-application nuanced policies that some security frameworks require, potentially needing complementation with cloud-native security groups or third-party firewall solutions.
---