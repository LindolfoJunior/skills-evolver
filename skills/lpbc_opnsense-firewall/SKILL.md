---
name: lpbc_opnsense-firewall
description: Design, build, audit, troubleshoot and automate OPNsense firewalls — filter and NAT rules, aliases (GeoIP, URLTable, BGP ASN), interfaces, VLANs, LAGG, CARP/pfsync high availability, gateways and multi-WAN, FRR (BGP/OSPF/BFD), IPsec, OpenVPN instances, WireGuard, Unbound/Dnsmasq/Kea DHCP, Suricata IDS/IPS, Zenarmor, HAProxy, dummynet shaping, certificates, the REST API, and config.xml analysis. Use whenever the user mentions OPNsense, Deciso, configctl, opnsense-update, os-* plugins, the OPNsense API, or is planning, executing or validating a migration from pfSense to OPNsense. Also use when comparing the two platforms, mapping pfSense features to OPNsense equivalents, or building a cutover and rollback plan for a firewall replacement.
---

# OPNsense Firewall

OPNsense is a FreeBSD-based firewall that shares ancestry with pfSense but has
diverged substantially: a different configuration schema, a full REST API, a
plugin ecosystem with different names and capabilities, and a twice-yearly
release cadence that moves faster than pfSense's. Treat familiarity with pfSense
as useful intuition and dangerous specifics — the concepts transfer, the details
frequently do not.

## Operating posture

- **Work from the exported `config.xml`** when auditing or planning. It is the
  complete description of the box, and reading it beats reasoning about GUI
  screenshots. See `references/config-xml.md`.
- **Never propose a change without its rollback.** OPNsense has an unusually good
  safety net — `opnsense-revert` for packages, config history with diffs in the
  GUI, and `/conf/backup/` — but a rule that cuts management access still needs
  console recovery.
- **Verify the version before asserting behaviour.** Options move between
  releases more often here than on pfSense.

### Things that lock you out

- Editing the rule permitting management access on the interface you are using.
- Changing the WebGUI listen interface, port, or certificate.
- Switching Outbound NAT to Manual with an incomplete rule set.
- Enabling Suricata in IPS mode with no bypass for management and HA networks.
- Reassigning interfaces, which renumbers `optN` and detaches rules.

Recovery: the console menu offers *Reset to factory defaults*, *Restore a backup*,
*Reset root password*, and a shell. From the shell, `configctl firmware restore`
and `pfctl -d` are last resorts. In the GUI, **System → Configuration → History**
shows every saved revision with a diff and a one-click revert — the single most
useful safety feature on the platform, and worth pointing out to anyone
migrating from pfSense.

## Where to look

| Task | Reference |
|---|---|
| Schema, backups, revision history, parsing an export | `references/config-xml.md` |
| Rule order, aliases, NAT, states, categories | `references/firewall-nat.md` |
| Interfaces, VLANs, LAGG, virtual IPs | `references/interfaces-vlans-lagg.md` |
| Gateways, priorities, groups, policy routing, FRR | `references/routing-multiwan-frr.md` |
| CARP, pfsync, HA sync, failover testing | `references/ha-carp.md` |
| IPsec, OpenVPN instances, WireGuard, PKI | `references/vpn.md` |
| Unbound, Dnsmasq, Kea, DHCPv6/RA | `references/dns-dhcp.md` |
| Suricata, Zenarmor, HAProxy, ACME, monitoring plugins | `references/plugins-services.md` |
| Diagnosing drops, captures, logs, `configctl` | `references/troubleshooting.md` |
| **Migrating from pfSense** — mapping, order of work, cutover | `references/migration-from-pfsense.md` |
| REST API, automation, bulk changes, config as code | `references/api-automation.md` |

## Versioning

OPNsense releases twice a year as `YY.M` with a codename:

- **25.7** — Dnsmasq became the default DHCP provider.
- **26.1 "Witty Woodpecker"** — legacy ISC DHCP deprecated and moved to a plugin;
  Dnsmasq and Kea are the supported DHCP/DNS/RA providers.
- **26.7 "Xenial Xenops"** — FreeBSD 15.1; Outbound NAT migrated to the new
  Source NAT architecture; continued migration of legacy pages to the MVC
  framework.

Two consequences worth stating whenever they apply:

- The **major upgrade path is sequential**. You cannot jump several majors; check
  the supported upgrade path for the installed version before advising one.
- Because pages migrate from legacy PHP to the MVC framework release by release,
  a menu path from a blog post or an older answer may no longer exist. When a
  path matters, say which version you are describing.

`opnsense-update -c` checks; `opnsense-update` applies; `opnsense-revert -r <ver>
<pkg>` rolls a single package back. Firmware health is checked from
System → Firmware → Status, and `opnsense-verify` validates package signatures.

## Building something new

The order that avoids rework:

1. Interfaces — assign, enable, address. VLANs and LAGG first, then assignment.
2. Virtual IPs, if HA. Get VHIDs planned before creating anything.
3. Gateways and their monitoring.
4. Aliases. Build the vocabulary before the rules — a ruleset written against
   named aliases stays auditable, one written against raw CIDRs does not.
5. Filter rules, then NAT.
6. Services: DHCP, DNS, VPN.
7. HA sync last, once the primary is correct, so you are not replicating a
   half-built configuration.

## Reviewing an OPNsense configuration

Findings that consistently matter:

- A broad pass rule above a narrower block — rules are **first match wins** per
  interface.
- Rules placed on the interface where traffic *leaves* rather than *enters*.
- Manual Outbound NAT missing a rule for a segment.
- Services bound to a node address instead of a CARP VIP on an HA pair.
- Aliases of type Host containing FQDNs, whose meaning changes with DNS.
- Suricata enabled but not in blocking mode, described internally as "IPS".
- Rules without categories or descriptions in a large ruleset — OPNsense's
  category system makes a several-hundred-rule set navigable, and not using it
  is a real maintainability finding, not a style nit.
- No remote syslog, so the first serious incident has no evidence.

Rank findings by consequence and name the specific rule and interface.

## Learned rules (promoted)

None yet. Lessons accumulate in `LEARNINGS.md` and are promoted here once they
reach the hub's threshold.
