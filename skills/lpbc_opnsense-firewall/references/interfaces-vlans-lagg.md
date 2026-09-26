# Interfaces, VLANs, LAGG and virtual IPs

## Assignment

Three layers, same as any FreeBSD firewall:

1. **Devices** — `igb0`, `vmx1`, `ix0`.
2. **Virtual interfaces** — `lagg0`, `lagg0.105`, `bridge0`, `ovpns3`, `wg0`.
3. **Assignments** — `wan`, `lan`, `opt1`…`optN`, created under
   **Interfaces → Assignments**.

Only assignments are addressable by rules, NAT, gateways and services. OPNsense
lets you give each assignment a descriptive name in the UI, but the underlying
identifier stays `optN` and that is what appears in `config.xml`. Always resolve
`optN` → description before reporting anything.

Changing an assignment rewires every rule referencing it. On a live box this is
the most dangerous single operation available.

Order when adding a segment: VLAN → assign → enable and address → rules →
DHCP/DNS → **outbound NAT if the mode is Manual**. The last step is the one
people forget, and the symptom is "the new VLAN has no internet while everything
else works".

## VLANs

**Interfaces → Other Types → VLAN**: parent device, 802.1Q tag, optional priority
(PCP), description.

- The parent should be an unassigned device or LAGG. Putting VLANs on an
  interface that also carries untagged traffic works but confuses everyone later.
- The switch port must be a trunk carrying those tags, and the native/untagged
  VLAN must match what the firewall expects.
- **QinQ** is a separate type for stacked tags.
- VLAN hardware offload can cause loss on some NICs; the mitigation lives under
  Interfaces → Settings (disable VLAN hardware filtering). Suspect it when small
  packets pass and large ones do not.
- **Inter-VLAN routing is on by default.** Two addressed VLAN interfaces can
  reach each other unless rules say otherwise. Segmentation is a property of the
  ruleset, not of having VLANs — say so plainly when reviewing a network
  described as "segmented".

## LAGG

**Interfaces → Other Types → LAGG**: members, protocol, description.

| Protocol | Behaviour |
|---|---|
| `lacp` | 802.3ad negotiated. Needs switch configuration. Balances by hash |
| `failover` | Primary carries traffic, others standby. No switch config |
| `loadbalance` | Static hash balancing, no negotiation |
| `roundrobin` | Per-packet; reorders TCP. Avoid |

- `failover` is correct when the members land on **different switches** without
  MLAG, or when the switch cannot do LACP. It buys redundancy, not bandwidth.
- LACP against a misconfigured switch flaps. `ifconfig lagg0` shows per-port
  state; each member should read `ACTIVE,COLLECTING,DISTRIBUTING`.
- The usual layout is `lagg0` unassigned with each segment as `lagg0.<tag>`.
- On virtualised platforms the hypervisor usually already provides NIC
  redundancy, making a guest-level LAGG redundant. Worth questioning during a
  rebuild, but not automatically wrong — it is sometimes required to match the
  physical switch design.

## Virtual IPs

**Interfaces → Virtual IPs → Settings** (note: not under Firewall, as in
pfSense).

| Mode | Use |
|---|---|
| **CARP** | HA shared address. Needs VHID, password, advskew |
| **IP Alias** | Extra address. Can be stacked on a CARP VIP so it follows failover |
| **Proxy ARP** | Firewall answers ARP for addresses it does not hold. Cannot be bound by services |
| **Other** | Known for NAT purposes, not answered for. Used with routed blocks |

- Services that must **listen** on an address (Unbound, OpenVPN, WireGuard,
  HAProxy, the WebGUI) need **CARP or IP Alias**.
- VHID must be unique **per broadcast domain**. The same VHID on different VLANs
  is fine; twice on one VLAN means both nodes fight for master.
- On a hypervisor, the broadcast domain is the virtual switch — two firewall
  pairs on one portgroup will collide on VHIDs.
- A large routed block is usually handled as IP Aliases stacked on a CARP VIP, or
  as *Other* with static routes from upstream.

## Assigned VPN interfaces

OpenVPN instances (`ovpnsN`/`ovpncN`), WireGuard (`wg0`…) and IPsec VTI can be
assigned as interfaces.

- Assignment gives the tunnel its own rules tab, and is **required** for policy
  routing over it, for including it in a gateway group, and for running FRR
  across it.
- WireGuard specifically wants an assigned interface for anything beyond the
  simplest setup — gateway creation and routing depend on it.
- An assigned-but-disabled VPN interface is a classic trap: the tab exists, rules
  look configured, nothing matches.

When a design uses one OpenVPN instance per tenant or per purpose, each assigned
interface is its own security zone. Document and review them individually; the
aggregate rule count hides how much surface there is.

## Bridges

`bridge0` under Other Types. Whether the firewall filters bridged traffic depends
on `net.link.bridge.pfil_*` tunables under Interfaces → Settings. Bridging in a
firewall is legitimate for transparent filtering and is also a common workaround
for an addressing problem — when you find one, establish which it is before
carrying it into a rebuild.
