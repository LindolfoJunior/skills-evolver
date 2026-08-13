# Interfaces, VLANs, LAGG and virtual IPs

## The assignment layer

pfSense separates three things that people conflate:

1. **Devices** — `igb0`, `vmx1`, `ix0`. What FreeBSD sees.
2. **Virtual interfaces** — `lagg0`, `lagg0.105`, `bridge0`, `ovpns3`, `gre0`.
   Built on devices, still not usable by rules.
3. **Assignments** — `wan`, `lan`, `opt1`…`optN`. The only names rules, NAT,
   gateways, DHCP and services can reference.

Everything user-facing binds to the assignment name. Renaming the *description*
is free; changing the *assignment* silently rewires the firewall. When a config
shows `opt17` with description `VPN_S2S_PARTNER`, always report the description —
`opt17` is meaningless to a human and to your future self.

Order of operations when adding a segment: create the VLAN → assign it → enable
and address it → add rules → add DHCP/DNS → add outbound NAT if the mode is
Manual. Skipping the last step is the classic "new VLAN has no internet".

## VLANs

Defined in `<vlans>` as parent device + 802.1Q tag:

```xml
<vlanif>lagg0.105</vlanif>
<if>lagg0</if>
<tag>105</tag>
<descr><![CDATA[SERVERS]]></descr>
```

- The parent must be a device or LAGG, never an already-assigned interface with
  an IP, unless you deliberately want tagged and untagged traffic on the same
  wire (works, but confuses everyone later).
- The switch port must be a **trunk** carrying those tags. If the native/untagged
  VLAN on the switch differs from what pfSense expects, one segment works and the
  rest silently do not.
- Hardware VLAN filtering/offload (`vlanhwfilter`, `vlanhwtag`) causes packet
  loss on some NICs; the standard mitigation is disabling VLAN hardware offload
  in System → Advanced → Networking. Suspect it when a VLAN passes small packets
  but not large ones.
- **Inter-VLAN routing is on by default** once two VLANs are assigned and
  addressed — there is no implicit isolation. Segmentation exists only because
  rules enforce it. Say this explicitly when reviewing a "segmented" network whose
  VLAN interfaces all have a permissive pass rule.

## LAGG

Defined in `<laggs>`: members, protocol, description.

| Protocol | Behaviour |
|---|---|
| `lacp` | 802.3ad, negotiated. Requires switch-side configuration. Load balances by hash |
| `failover` | Primary member carries all traffic; others idle. No switch config needed |
| `loadbalance` | Static hash-based balancing, no negotiation |
| `roundrobin` | Per-packet, causes reordering. Avoid for TCP |
| `none` | Members present but unused |

Practical points:

- `failover` is the right choice when the switch cannot do LACP or when the
  members land on **different switches** without MLAG. It gives redundancy, not
  bandwidth.
- LACP with a misconfigured switch usually presents as an interface that comes up
  and then flaps. `ifconfig lagg0` shows per-port LACP state — check for
  `ACTIVE,COLLECTING,DISTRIBUTING` on each member.
- A LAGG cannot be an assigned interface *and* a VLAN parent with conflicting
  addressing. The common, correct layout is: `lagg0` unassigned, every segment as
  `lagg0.<tag>`.
- On virtual platforms (VMware `vmx*`, Proxmox `vtnet*`), a LAGG inside the guest
  is usually redundant with what the hypervisor already does. Flag it as
  complexity worth questioning during a rebuild, but do not assume it is wrong —
  it is sometimes required to match an existing switch design.

## Virtual IPs

Configured under Firewall → Virtual IPs, stored in `<virtualip>`.

| Mode | Use |
|---|---|
| **CARP** | HA shared address. Requires `vhid`, `advskew`, password. See `ha-carp.md` |
| **IP Alias** | Extra address on an interface. Can be stacked on a CARP VIP to add addresses that follow failover |
| **Proxy ARP** | Answers ARP for addresses the firewall does not hold. Cannot be used by firewall services themselves |
| **Other** | Address the firewall knows about for NAT but does not answer for; used with routed subnets |

Rules of thumb:

- If a service on the firewall must *listen* on the address (VPN, HAProxy,
  WebGUI), it must be **CARP or IP Alias**. Proxy ARP and Other cannot be bound.
- On an HA pair, a routed public block is usually handled as *Other* or as IP
  Aliases **on top of** a CARP VIP, so it follows the master.
- `vhid` must be unique **per broadcast domain**, not globally. The same `vhid`
  on two different VLANs is fine and normal; the same `vhid` twice on one VLAN is
  a conflict that manifests as both nodes claiming master.
- VIPs are referenced elsewhere by generated ID (`_vip<hash>`), notably by IPsec
  phase 1 `<interface>`, gateway group monitor addresses, 1:1 NAT and HAProxy
  frontends. Recreating a VIP produces a new ID and orphans those references —
  check them after any VIP rebuild.

## Assigned VPN interfaces

`ovpnsN` / `ovpncN` (OpenVPN) and `ipsecN` can be assigned. Assigning them
changes behaviour in ways that surprise people:

- Once assigned and **enabled**, the interface gets its own rules tab and its
  rules take precedence over the OpenVPN tab's rules for that instance.
- Assignment is required for policy routing over the tunnel, for gateway groups
  containing the tunnel, and for FRR/dynamic routing across it.
- An assigned-but-disabled VPN interface is a common trap: the tab exists, rules
  look present, nothing matches.

A config with many `ovpnsN` assignments (one per tunnel) indicates per-tunnel
policy control — treat each as its own security zone when documenting.

## Bridges

`<bridges>` create L2 bridges between interfaces. Filtering on a bridge depends
on the `net.link.bridge.pfil_*` tunables, and the defaults changed across
versions. Bridging in a firewall is legitimate for transparent filtering but
frequently used to paper over an addressing problem — when you see one, ask what
it is for before preserving it in a rebuild.
