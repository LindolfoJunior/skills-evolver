# High availability: CARP, pfsync, config sync

pfSense HA is three independent mechanisms that people treat as one. They fail
independently, and diagnosing HA means knowing which of the three is broken.

| Mechanism | Purpose | Failure looks like |
|---|---|---|
| **CARP** | Shared virtual IPs; elects a master per VHID | Both nodes master (split brain), or backup never takes over |
| **pfsync** | Replicates the **state table** | Failover works but every existing connection drops |
| **XMLRPC config sync** | Copies configuration primary → secondary | Failover works, then traffic is blocked by a stale ruleset |

## CARP

Each CARP VIP has a VHID, a password, a base advertising frequency and a skew.

- **Skew decides the master**: lower wins. Convention is `advskew 0` on the
  primary and `100` on the secondary for every VIP.
- **VHID must be unique per broadcast domain.** Reusing a VHID across different
  VLANs is fine; reusing it twice in one VLAN makes both nodes fight. On a
  hypervisor, "broadcast domain" means the virtual switch — two firewall pairs on
  the same portgroup will collide.
- CARP uses **multicast** (protocol 112) and requires the WAN/LAN switch and any
  hypervisor vSwitch to pass it. On VMware, promiscuous mode / forged transmits /
  MAC address changes must be allowed on the portgroup or CARP never converges.
  This is the number-one cause of split brain in virtualised pairs.
- Status → CARP shows MASTER/BACKUP/INIT per VIP. **INIT** means the parent
  interface is down or the VIP's subnet does not match the interface.
- Temporary maintenance: "Enter Persistent CARP Maintenance Mode" demotes the
  node cleanly rather than yanking cables.

Every VIP that a service binds to must exist on both nodes with the same VHID
and password. A VIP present on only one node is invisible until a failover, then
takes the service with it.

## pfsync

Replicates state so established sessions survive failover.

- Runs on a **dedicated interface** between the nodes — a direct cable or an
  isolated VLAN. Putting pfsync on a shared production VLAN works but leaks state
  data and competes with user traffic.
- Configured as `pfsyncenabled`, `pfsyncinterface`, `pfsyncpeerip`. The peer IP
  is the *other* node's address on that interface.
- The sync interface needs a pass rule for pfsync traffic. Nodes silently fail to
  sync if the interface has a restrictive ruleset — check this before blaming
  CARP.
- pfsync does **not** replicate everything: NAT state is included, but IPsec SAs,
  OpenVPN sessions and DHCP leases are not. Expect VPNs to re-establish on
  failover regardless of pfsync health.

Verify with `pfctl -s info` on both nodes — the state counts should track each
other closely.

## XMLRPC configuration sync

The primary pushes selected config sections to the secondary over the WebGUI API.

Key point that governs all HA work: **anything listed as synchronised must be
edited on the primary only.** Editing it on the secondary works until the next
sync, then vanishes without warning — and the user experiences it as "the change
did not stick".

Typical settings (`<hasync>`):

```
pfsyncenabled            = on
pfsyncinterface          = opt1
pfsyncpeerip             = 192.168.78.2
synchronizetoip          = 192.168.78.2
username                 = sync.user
synchronizerules / nat / aliases / virtualip / ipsec / openvpn / certs / users … = on
```

Notes:

- Use a **dedicated sync account**, not `admin`, and give it only the sync
  privilege. The password is stored in plaintext in `config.xml`.
- `synchronizetoip` must be reachable and must trust the sync user; sync failures
  are logged to the system log on the primary and are easy to miss.
- **Interface assignments, hostnames, and the VIP skew values are not synced** —
  by design, since the nodes must differ. This is why HA nodes must have identical
  hardware/NIC ordering: a mismatch means the synced rules reference `opt5` on a
  box where `opt5` is a different segment.
- Package configuration is only partially synced, and some packages (FRR, HAProxy)
  have their **own** sync settings inside the package. Enabling `hasync` does not
  cover them. Check each package individually.

## Designing an HA pair

- Both nodes need their **own** unique address on every interface, plus the
  shared CARP VIP. Clients point at the VIP; the node addresses are for
  management and monitoring.
- **Outbound NAT must translate to the CARP VIP.** Otherwise return traffic for
  sessions established through node A arrives at node B after failover and is
  dropped as out-of-state.
- Services must bind to the CARP VIP: DHCP failover peers, DNS resolver listen
  address, OpenVPN/IPsec local address, HAProxy frontends.
- IPsec phase 1 must be bound to a CARP VIP (`<interface>_vip<hash></interface>`)
  so the tunnel follows the master.
- DHCP: ISC dhcpd has explicit failover peering between the nodes. Kea's HA is
  newer — confirm it is configured, not merely enabled, when both nodes serve the
  same scope.
- Monitoring should alert on **both** "node down" and "node is master
  unexpectedly", since a silent failover that nobody notices means running
  unprotected on one node.

## Testing failover

Ordered from least to most disruptive:

1. Enter persistent CARP maintenance mode on the primary. Watch Status → CARP on
   the secondary go MASTER, confirm traffic continues, then exit maintenance.
2. Pull/disable the primary's uplink to test link-state-driven failover.
3. Reboot the primary.

During each test, verify three separate things: the VIPs moved, existing sessions
survived (pfsync), and the secondary's ruleset is current (config sync). A test
that only checks "traffic still flows" misses the stale-config failure mode
entirely, which then surfaces months later during a real outage.

## Common findings when auditing an HA pair

- Config sync enabled but the secondary's config is weeks old (sync user broken).
- VIPs added on the primary that were never created on the secondary.
- Outbound NAT translating to the interface address instead of the CARP VIP.
- pfsync running over the production LAN.
- Both nodes running FRR/BGP without a CARP status binding.
- No monitoring on CARP state, so failovers are discovered by accident.
