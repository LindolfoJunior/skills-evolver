# High availability: CARP, pfsync, config sync

Three independent mechanisms that fail independently. Diagnosing HA means knowing
which one is broken.

| Mechanism | Purpose | Failure looks like |
|---|---|---|
| **CARP** | Shared VIPs, master election per VHID | Both nodes master, or backup never takes over |
| **pfsync** | Replicates the state table | Failover works, every existing connection drops |
| **Config sync (XMLRPC)** | Copies configuration primary → backup | Failover works, then a stale ruleset blocks traffic |

## CARP

Configured per virtual IP under **Interfaces → Virtual IPs → Settings**;
status at **Interfaces → Virtual IPs → Status**.

- **Skew decides master**: lower wins. Convention is `advskew 0` on the primary,
  `100` on the backup, for every VIP.
- **VHID unique per broadcast domain.** Reuse across VLANs is fine; reuse within
  one VLAN makes both nodes claim master.
- CARP uses **multicast (IP protocol 112)**. Switches and hypervisor vSwitches
  must pass it. On VMware this means the portgroup needs **promiscuous mode,
  forged transmits and MAC address changes** allowed — the single most common
  cause of split brain in virtual deployments, and worth checking first whenever
  a virtualised pair misbehaves.
- **INIT** state means the parent interface is down or the VIP subnet does not
  match the interface.
- **System → High Availability → Status** offers per-service maintenance actions
  and a clean way to demote a node — use it instead of pulling cables.

Every VIP a service binds to must exist on **both** nodes with the same VHID and
password. A VIP that exists only on the primary is invisible until failover, then
takes the service with it.

## pfsync

Configured under **System → High Availability → Settings**.

- Runs on a **dedicated interface** — a direct link or an isolated VLAN. On a
  shared production VLAN it works, leaks state information and competes with user
  traffic.
- The sync interface needs a pass rule permitting pfsync between the nodes.
  A restrictive ruleset there silently prevents synchronisation.
- pfsync replicates firewall and NAT state. It does **not** replicate IPsec SAs,
  OpenVPN sessions, WireGuard handshakes or DHCP leases — those re-establish
  after failover regardless.

Verify with `pfctl -s info` on both nodes; state counts should track each other.

## Configuration synchronisation

Also under **System → High Availability → Settings**: the backup's address, a
sync username and password, and a list of services to synchronise.

The rule that governs all HA work: **anything synchronised must be edited on the
primary only.** Editing it on the backup works until the next sync, then
silently reverts — experienced by the user as "my change did not stick".

- Use a **dedicated account** with only the sync privilege, not `root`. The
  password is stored in the config in recoverable form.
- **Not synchronised, by design**: interface assignments, hostnames, CARP skews,
  and anything else that must differ. That is why HA nodes need identical NIC
  ordering — otherwise synced rules reference an `optN` that means something
  different on the backup.
- Plugin configuration synchronisation is **per plugin**, and enabling HA sync
  does not automatically cover them. Check each plugin's own settings —
  Suricata, HAProxy, FRR and Unbound blocklists each have their own behaviour.
- Sync failures are logged on the primary and are easy to miss. Monitor for
  them, or verify periodically by comparing config revision timestamps.

## Designing a pair

- Each node keeps its **own** address on every interface, plus the shared CARP
  VIP. Clients use the VIP; node addresses are for management and monitoring.
- **Outbound NAT translates to the CARP VIP**, never the node address.
- Services bind to the CARP VIP: Unbound listen address, DHCP options
  (gateway/DNS), OpenVPN and WireGuard local address, IPsec local endpoint,
  HAProxy frontends.
- Router Advertisements must advertise the **CARP VIP** as the router.
- DHCP: Kea has HA support; Dnsmasq does not offer peer failover in the same way,
  so a pair typically splits scopes or accepts that only the master serves. Decide
  this deliberately rather than discovering it during a failover.
- FRR must run only on the master — see `routing-multiwan-frr.md`.

## Testing failover

1. Use the HA status page to demote the primary. Confirm VIPs move, traffic
   continues, then restore.
2. Disable the primary's uplink to test link-state failover.
3. Reboot the primary.

Each time, verify **three separate things**: the VIPs moved, existing sessions
survived (pfsync), and the backup's configuration is current (config sync). A
test that only checks "traffic still flows" misses the stale-config failure
entirely — which then surfaces during a real outage months later.

## Common audit findings

- Config sync enabled but the backup's config is weeks old.
- VIPs created on the primary and never on the backup.
- Outbound NAT translating to an interface address.
- pfsync sharing a production VLAN.
- Plugin configuration not synchronised because the plugin's own sync was never
  enabled.
- FRR running on both nodes without CARP awareness.
- No alerting on CARP state, so failovers go unnoticed and the pair runs
  unprotected on one node.
