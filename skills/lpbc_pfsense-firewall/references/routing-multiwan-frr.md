# Routing, multi-WAN and FRR

## Gateways

A gateway is a next hop bound to an interface (`<gateway_item>`): name,
interface, address (or `dynamic`), IP protocol, weight, and monitoring settings.

- **Monitor IP** — defaults to the gateway address. Point it at something that
  reliably answers ICMP and is *beyond* the next hop (e.g. a public resolver) when
  the gateway itself does not respond to ping, otherwise the gateway is marked
  down permanently. Conversely, monitoring an address that is up while the path
  is broken makes failover never trigger.
- **Weight** — used for load balancing within a group. A weight of 15 vs 1 means
  roughly 15:1 of new connections.
- Thresholds (latency, packet loss, probe interval) live per gateway under
  advanced settings. Aggressive thresholds cause flapping; the failover then
  costs more than the fault.
- Gateway state is visible at Status → Gateways and via `dpinger` logs.

## Gateway groups

A group orders gateways into **tiers**. Same tier = load balance across them;
lower tier number = higher priority for failover.

```
ISP_GROUP1_IPV4:
  ISP_01_IPV4 | tier 1 | monitor via _vip6372d2a507679
  ISP_02_IPV4 | tier 2 | monitor via _vip6372d2a507679
```

- The third pipe-delimited field is the **monitor source VIP** — on an HA pair,
  monitoring must source from the CARP VIP so the backup node does not generate
  its own probes and diverge.
- **Trigger level** decides what counts as "down": member down, packet loss,
  high latency, or either. `down` only fails over on a dead gateway, which is
  correct for BGP-backed links and wrong for consumer links that degrade before
  they die.
- A group can be the **default gateway** (`<defaultgw4>` naming a group). That
  makes the default route dynamic, which is usually what people want, but it also
  means "the default gateway" is not a fixed answer when troubleshooting.
- IPv4 and IPv6 need **separate groups**. A v4-only group leaves IPv6 pinned to a
  single WAN, and the failure is invisible until the v6 path dies.

Groups do not affect traffic *originating on the firewall* the same way they
affect transit traffic — services on the box follow the routing table. Set
System → Advanced → Miscellaneous → *Default gateway switching* if you need the
firewall's own traffic (updates, DNS, VPN dial-out) to follow failover.

## Policy routing

Setting a gateway on a firewall rule overrides the routing table for matching
traffic. The two rules that keep this sane:

1. **Except local and VPN destinations first.** Put a pass rule to a
   `LOCAL_NETWORKS` alias, with no gateway, above every policy-routed rule.
   Without it, inter-VLAN and VPN traffic is forced out the WAN and dropped.
2. **Policy-routed rules must precede general pass rules**, or they never match.

Reply-path handling is automatic for traffic that arrives on a WAN
(`reply-to` is added), which is what allows multiple WANs to work at all. It
breaks when a WAN interface is a member of a bridge or when the gateway is on a
different subnet than the interface — both worth checking when only one WAN
works.

## Static routes

`<staticroutes>` map a destination network to a gateway. Two recurring problems:

- **Asymmetric routing.** If the return path does not come back through the
  firewall, `pf` drops the reply as out-of-state. Fixes, in order of preference:
  fix the topology; add the interface to a bypass; set the rule's state type to
  `sloppy`.
- A static route to a network that is *also* reachable through a policy-routed
  rule produces inconsistent behaviour depending on which matched first.

Per-VLAN gateways (a gateway defined on each internal VLAN pointing at a
downstream L3 switch) indicate the firewall is not the only router. Document
which device owns which prefix before changing anything, because the firewall's
view is incomplete by design.

## FRR (dynamic routing)

The `frr` package brings FRRouting: Zebra (global), BGP, OSPFv2, OSPFv3, RIP,
BFD, plus route-maps, prefix-lists and access-lists. Its configuration lives
under `<installedpackages>` in sub-trees like `frrglobal`, `frrbgp`,
`frrbgpneighbors`, `frrospfd`, `frrospfdareas`, `frrospfdinterfaces`,
`frrglobalroutemaps`, `frrglobalprefixes`, `frrglobalacls`, `frrbfd`.

### What to check first

- **Router ID** — must be unique per router and stable. Unset router IDs cause
  adjacency churn after reboots.
- **BGP AS number and neighbors** — each neighbor has remote AS, optional
  password, timers, and inbound/outbound route-maps or prefix-lists.
- **Filtering.** A BGP session with no outbound prefix-list will happily
  re-advertise everything it learns. Verify that both directions are filtered;
  this is the highest-consequence review finding in any BGP config.
- **Redistribution** — `redistribute connected`/`static`/`ospf` leaks internal
  prefixes upstream if unfiltered.
- **BFD** — sub-second failure detection. Only useful if the peer also runs it,
  and it makes flapping links worse if timers are too aggressive.

### FRR and CARP

On an HA pair, FRR must only speak from the **master**. The `frr` package has a
CARP status check (bind to a CARP VIP / "CARP status IP") for exactly this. Two
nodes with the same router ID both peering is a classic split-brain that appears
as route flapping across a failover. Verify this setting explicitly whenever HA
and FRR appear together.

### FRR and gateway groups

BGP-learned routes and gateway-group failover are two independent failover
mechanisms. Running both means the outcome depends on which reacts first. When a
config has BGP to both upstreams *and* a gateway group over the same links,
say so plainly and ask which one is meant to be authoritative — usually BGP for
transit and the gateway group only for the firewall's own traffic and for
policy-routed rules.

### Inspecting

```sh
vtysh -c "show ip bgp summary"
vtysh -c "show ip bgp neighbors <ip> advertised-routes"
vtysh -c "show ip ospf neighbor"
vtysh -c "show ip route"
vtysh -c "show running-config"
```

`show running-config` from `vtysh` is authoritative; the GUI is a generator and
can silently omit options it does not model. Compare the two when behaviour does
not match the GUI.

## Interaction summary

When several routing mechanisms coexist, precedence for transit traffic is:

1. Policy routing on a matching firewall rule (overrides everything)
2. `reply-to` for traffic that arrived on a WAN
3. The routing table — most specific prefix wins, whether static or learned
4. The default gateway (or gateway group)

Diagnose in that order. Most "the route is right but traffic goes the wrong way"
cases are a policy-routing rule matching earlier than expected.
