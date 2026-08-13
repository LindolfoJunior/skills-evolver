# Routing, multi-WAN and FRR

## Gateways

**System → Gateways → Configuration**. Each gateway is a next hop bound to an
interface, with monitoring settings.

Differences from pfSense worth stating explicitly:

- OPNsense uses **Priority** where pfSense used *Tier*. Lower is preferred. Same
  concept, different word — this trips people up in migration documents.
- Gateways have an explicit **"Far Gateway"** option for next hops outside the
  interface subnet, and **"Disable Gateway Monitoring"** for peers that do not
  answer probes.
- Monitoring uses `dpinger`. If the gateway itself does not answer ICMP, set a
  **Monitor IP** beyond it — otherwise the gateway is permanently down. The
  opposite failure is just as common: monitoring something always reachable means
  failover never triggers.
- Status lives at System → Gateways → Status, with current RTT and loss.

## Gateway groups

**System → Gateways → Group**. Members get a priority; equal priorities load
balance, different priorities fail over.

- **Trigger level** decides what counts as down: member down, packet loss, high
  latency, or a combination. `down` alone is right for BGP-backed transit and
  wrong for links that degrade before dying.
- On an HA pair, the **monitor source must be the CARP VIP**, so the backup node
  is not generating independent probes and reaching different conclusions.
- IPv4 and IPv6 need **separate groups**. A v4-only group leaves IPv6 pinned to
  one WAN, and nobody notices until that path fails.
- A group can be the default gateway, making the default route dynamic.

Traffic originating **on the firewall** follows the routing table rather than the
group, unless gateway switching is enabled under Firewall → Settings → Advanced.
That matters for the box's own updates, DNS and VPN dial-out.

## Policy routing

Setting a gateway on a filter rule overrides the routing table for matching
traffic.

Two rules keep it sane:

1. **Except local and VPN destinations first** — a pass rule to a
   `LOCAL_NETWORKS` alias with **no** gateway set, above the policy-routed rules.
   Without it, inter-VLAN and VPN traffic is forced out the WAN and disappears.
2. Policy-routed rules must precede any general pass rule, or they never match.

`reply-to` is applied automatically to traffic arriving on a WAN, which is what
makes multi-WAN work. It can be disabled globally under Firewall → Settings →
Advanced when a design needs it — rarely, and with consequences.

## Static routes

**System → Routes → Configuration**. The recurring problem is asymmetry: if the
return path bypasses the firewall, `pf` drops the reply as out-of-state. Fix the
topology where possible; use `sloppy` state where not.

Per-VLAN gateways pointing at downstream L3 switches mean the firewall is not the
only router in the path. Establish who owns which prefix before changing routing.

## FRR (`os-frr`)

Install from System → Firmware → Plugins. Provides Zebra, BGP, OSPFv2, OSPFv3,
RIP, BFD, PIM, plus route-maps, prefix-lists and access-lists, configured under
**Routing** in the menu.

The configuration model differs from the pfSense FRR package, so a migration
means re-entering it, not copying it. Work from the pfSense `vtysh -c "show
running-config"` output rather than from its GUI — the running config is
authoritative and maps directly onto what FRR needs here.

### What to verify

- **Router ID** — unique and explicitly set. Unset IDs cause adjacency churn
  after reboots.
- **BGP filtering in both directions.** A session with no outbound prefix-list
  will re-advertise what it learns. This is the highest-consequence finding in
  any BGP review; check it before anything else.
- **Redistribution** — `connected`, `static`, `ospf` redistribution leaks
  internal prefixes upstream unless filtered.
- **Timers and BFD** — sub-second detection is only useful if the peer runs it
  too, and aggressive timers make a flapping link worse.
- **Raw config sections.** OPNsense's FRR plugin lets you paste raw FRR
  configuration for options the GUI does not model. Always read these — they are
  where the non-obvious behaviour lives.

### FRR and CARP

Only the **master** should speak routing protocols. The plugin has a CARP
integration for this (bind/enable based on CARP status). Two nodes peering with
the same router ID produces route flapping on every failover, and the symptom
appears far from the cause. Verify this whenever HA and FRR coexist.

### FRR and gateway groups

Running BGP to the upstreams *and* a gateway group over the same links means two
independent failover mechanisms whose interaction depends on timing. State that
plainly and establish which is authoritative — typically BGP for transit, with
the gateway group only governing the firewall's own traffic and policy-routed
rules.

### Inspecting

```sh
vtysh -c "show ip bgp summary"
vtysh -c "show ip bgp neighbors <ip> advertised-routes"
vtysh -c "show ip ospf neighbor"
vtysh -c "show ip route"
vtysh -c "show running-config"
```

The GUI has a diagnostics section exposing the same commands. When GUI and
`vtysh` disagree, `vtysh` is right.

## Precedence

For transit traffic:

1. Policy routing on a matching filter rule
2. `reply-to` for traffic that arrived on a WAN
3. Routing table — most specific prefix, static or learned
4. Default gateway or gateway group

Diagnose in that order. "The route is correct but traffic leaves the wrong way"
is nearly always a policy-routing rule matching earlier than expected.
