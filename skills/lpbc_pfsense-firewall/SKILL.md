---
name: lpbc_pfsense-firewall
description: Design, audit, troubleshoot, document and safely change pfSense CE and pfSense Plus firewalls — filter and NAT rules, aliases, interfaces, VLANs, LAGG, CARP/pfsync high availability, multi-WAN and gateway groups, FRR (BGP/OSPF/BFD), IPsec and OpenVPN, Unbound/Kea/ISC DHCP, Snort/Suricata, HAProxy, limiters and traffic shaping, certificates, and config.xml analysis. Use whenever the user mentions pfSense, Netgate, pfSense Plus, pfctl, config.xml backups, CARP virtual IPs, pfsync, gateway groups, outbound NAT modes, port forwards, floating rules, aliases, or is auditing, documenting, hardening, or migrating a FreeBSD-based firewall. Also use when reading an exported pfSense backup to produce an inventory, a rule review, or a migration plan.
---

# pfSense Firewall

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

pfSense is a FreeBSD distribution whose entire runtime state is generated from a
single XML document. Almost every question about a pfSense box — "why is this
traffic dropped?", "what breaks if I fail over?", "what do we actually run?" —
is answerable by reading `config.xml` plus a handful of `pfctl` commands. Work
from those two sources rather than from screenshots or memory of the GUI, because
GUI labels drift between versions while the config schema and `pf` semantics stay
stable.

## Operating posture

pfSense boxes are usually the single point of failure for an entire network, and
a bad rule is indistinguishable from an outage. Two habits prevent most
self-inflicted incidents:

- **Read before you write.** Ask for a fresh `config.xml` backup
  (Diagnostics → Backup & Restore) and answer from it. An inventory produced from
  the real config beats any assumption about what "should" be configured.
- **Never propose a change without its rollback.** For every change, state how to
  undo it and what the blast radius is if it goes wrong. pfSense keeps the last
  30 configs in `/cf/conf/backup/` and the console menu can restore them, but
  losing management access to a remote firewall is still a truck roll.

When the user asks you to make a change, produce the exact sequence of GUI steps
or config fragments and the verification command that proves it worked. Do not
assume you can reach the firewall — this skill works from exported configuration,
not from live access.

### Things that lock you out

Call these out explicitly whenever a proposed change touches them, because
recovery requires console or physical access:

- Editing the rule that permits management access on the interface you are
  connected through, or moving it below a block rule.
- Changing the WebGUI port/protocol, or enabling HTTPS with a certificate whose
  SAN does not match the name used.
- Setting **Outbound NAT to Manual** with an incomplete rule set — existing
  sessions survive, new ones do not.
- Disabling the anti-lockout rule (System → Advanced → Admin Access) without a
  replacement rule already in place.
- Reassigning interfaces, which renumbers `opt*` and silently detaches rules that
  referenced the old assignment.
- Enabling an IDS in blocking mode with no pass list covering the management
  network.

Recovery paths: console menu option 15 restores a recent config, option 11
restarts the WebGUI, and from the shell `pfctl -d` disables the packet filter
entirely (last resort — the box then forwards everything).

## Where to look

Read only the reference you need; each is self-contained.

| Task | Reference |
|---|---|
| Read/parse a backup, understand the schema, produce an inventory | `references/config-xml.md` |
| Rule evaluation order, aliases, floating rules, NAT of every kind, states | `references/firewall-nat.md` |
| Interface assignment, VLANs, LAGG, bridges, virtual IPs | `references/interfaces-vlans-lagg.md` |
| Gateways, gateway groups, policy routing, static routes, FRR BGP/OSPF/BFD | `references/routing-multiwan-frr.md` |
| CARP, pfsync, XMLRPC config sync, failover behaviour and testing | `references/ha-carp.md` |
| IPsec, OpenVPN, WireGuard, certificates and CAs | `references/vpn.md` |
| Unbound, DNS Forwarder, ISC vs Kea DHCP, DHCPv6, RA | `references/dns-dhcp.md` |
| Packages: Snort/Suricata, HAProxy, ACME, pfBlockerNG, monitoring agents | `references/packages-services.md` |
| Diagnosing drops, captures, state table, logs, lockout recovery | `references/troubleshooting.md` |

For a machine-readable inventory of a backup, run the bundled audit script —
see `references/config-xml.md`. It never prints secrets.

**Migrating to OPNsense?** Use this skill for the inventory and for
understanding what the pfSense side actually does, then switch to the
`lpbc_opnsense-firewall` skill, whose `references/migration-from-pfsense.md` carries
the mapping tables, order of work, and cutover/rollback plan.

## Versions matter more than they look

State the version you are reasoning about, and say so when behaviour is
version-dependent. The two lines diverge:

- **pfSense CE** — free, `2.x.y` (2.7.x, 2.8.x). 2.8.0 moved to FreeBSD 15 and
  made **Kea the default DHCP daemon**.
- **pfSense Plus** — Netgate, `YY.MM` (23.09, 24.03, 24.11, 25.07…). Ships
  features earlier; `25.07` brought Kea to parity with ISC (HA, DNS registration,
  custom config, DHCPv6-PD).

The `<version>` element at the top of `config.xml` is the **configuration schema
version, not the product version** — e.g. schema `22.2` corresponds to a Plus
22.x/CE 2.6-era config. Read the product version from the GUI dashboard or
`/etc/version`, and never infer it from the schema number alone.

ISC DHCP is end-of-life upstream. Any greenfield work should target Kea; treat
"we still run ISC dhcpd" as technical debt with a deadline.

## Safe change workflow

Use this whenever the user is about to modify a production firewall:

1. **Snapshot** — download `config.xml` and note the current revision string
   (`<revision><time>` and `<description>`).
2. **Locate** — find the exact objects affected (rule UUIDs/descriptions, alias
   names, interface `opt*` identifiers). Refer to them by description, not by
   position, since positions shift.
3. **State the blast radius** — which interfaces, which source networks, whether
   existing states survive. Rule changes do **not** kill existing states; the
   user usually must clear states (Diagnostics → States → Reset) for a block to
   take effect, and that itself is disruptive.
4. **Apply** — smallest possible change, one at a time.
5. **Verify** — a concrete command or GUI view that shows the intended effect
   (`pfctl -s rules`, a packet capture, the firewall log filtered to the rule).
6. **Watch the escape hatch** — on remote firewalls, keep a second session open,
   or use a scheduled reboot/config revert as a dead-man switch before touching
   anything that could cut access.

## Reviewing a rule set

When asked to audit rules, these are the findings that consistently matter more
than style issues:

- **`any` on the destination of a LAN-side pass rule** — usually intended, but
  worth confirming it is not on a segment that should be restricted.
- **Rules above the intended block** — pfSense uses first-match-wins per
  interface (every rule is emitted with `quick`), so a broad pass early in the
  list silently voids everything below it.
- **Rules on the wrong interface** — traffic is filtered on the interface where
  it *enters* the firewall. Reviewers routinely put "allow LAN to DMZ" on the DMZ
  interface, where it never matches.
- **Port forwards without their companion filter rule**, or with an
  auto-generated rule that was later edited by hand and no longer matches.
- **Disabled rules left in place** — they are documentation debt and a trap
  during migration; flag them for a decision rather than silently carrying them.
- **Aliases containing hostnames** — they resolve periodically, so a rule can
  quietly change meaning when DNS changes.
- **Interface-bound objects referencing `_vip<hash>`** — these bind a service to
  a specific CARP VIP by internal ID and do not survive being recreated on
  another box.

Present findings ranked by consequence, with the specific rule description and
interface, not as an undifferentiated list.

## Documenting a firewall

When the user wants documentation of an existing box, the useful artifact is not
a rule dump. Produce:

1. A **topology summary** — physical NICs, LAGG, VLAN tags and their purposes,
   IP ranges per segment.
2. A **path table** — for each pair of segments that is allowed to talk, the
   rule that permits it and the port set.
3. **Edge exposure** — every port forward and 1:1 NAT, with its internal target,
   grouped by external address.
4. **Failure behaviour** — what happens when each WAN drops, when the primary
   node dies, when a VPN peer disappears.
5. **Named risks** — end-of-life components, single points of failure, rules that
   nobody can explain.

Points 3 and 4 are what people actually cannot reconstruct from memory, so lead
with them.

## Learned rules (promoted)

None yet. Lessons accumulate in `LEARNINGS.md` and are promoted here once they
reach the hub's threshold.
