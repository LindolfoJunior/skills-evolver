# Troubleshooting

## Diagnostic order

Each step eliminates a class of causes; skipping ahead is what turns ten minutes
into an afternoon.

1. **State or new connection?** Existing sessions ignore new rules.
   Firewall → Diagnostics → States, or `pfctl -s state | grep <ip>`.
2. **Does the packet arrive?** Packet capture on the ingress interface. Nothing
   arriving means the problem is upstream — switching, VLAN tags, routing, client.
3. **Which rule matched?** Firewall → Log Files → **Live View**, filtered by
   address. It shows the matching rule directly.
4. **Right interface?** Filtering happens where traffic *enters*.
5. **Was it translated?** Inbound NAT precedes filtering, so the rule must
   reference the internal address and port.
6. **Where did it leave?** A policy-routing gateway on a rule overrides the
   routing table.
7. **Did the reply return?** Asymmetric routing appears as request in, reply
   dropped out-of-state.

## The tools worth knowing

**Firewall → Log Files → Live View** is the best diagnostic surface on the
platform: real-time, filterable by interface, action, address, port and rule,
with the matching rule identified. Start here for anything involving blocked
traffic.

**Interfaces → Diagnostics** collects packet capture, ARP/NDP tables, ping,
traceroute, netstat and port probe in one place.

**Firewall → Diagnostics → States** filters and kills selected states, which is
far better than a blanket reset.

**System → Configuration → History** shows every saved revision with a diff and
one-click revert. When something broke after a change, this identifies the change
in seconds — check it before theorising.

**Reporting → Insight** answers bandwidth questions from NetFlow data without
extra tooling.

## Shell commands

```sh
pfctl -s rules              # active rules in order
pfctl -vvsr                 # with counters — zero count means never reached
pfctl -s nat                # active NAT
pfctl -s info               # state table limits and usage
pfctl -t <alias> -T show    # live alias contents
pfctl -k <host>             # kill states for one host
pfctl -d                    # DISABLE filtering — last resort

tcpdump -ni <iface> host 10.0.0.5 and port 443
tcpdump -ni pflog0          # everything pf logged, live, with rule numbers

ifconfig -a                 # interfaces, VLANs, lagg, VIPs
netstat -rn                 # routing table
arp -an ; ndp -an

configctl -h                # list configd actions
configctl interface list ifconfig
configctl unbound status
configctl filter reload     # regenerate and reload the ruleset
configctl firmware status

opnsense-version            # actual product version
opnsense-update -c          # check for updates
opnsense-revert -r <ver> <pkg>
opnsense-patch <commit>     # apply an upstream fix
opnsense-verify             # verify package signatures

vtysh -c "show ip route"    # FRR, if installed
swanctl --list-sas          # IPsec
```

`configctl` is OPNsense-specific and worth knowing: it is the interface to the
`configd` backend that the GUI itself uses, so `configctl filter reload` does
exactly what clicking Apply does — useful when the GUI is unreachable but SSH
works.

`tcpdump -ni pflog0` shows blocked packets with the blocking rule number, live,
without touching the GUI.

## Lockout recovery

From the console menu: assign interfaces, set interface IP, reset the root
password, restore a backup, or drop to a shell. Option paths differ slightly
between versions — read the menu rather than trusting a remembered number.

From the shell:

- `pfctl -d` disables filtering entirely (restores access, removes all
  protection).
- `configctl webgui restart` restarts the web interface.
- Restoring a previous configuration from `/conf/backup/` recovers from a bad
  change.

**Prevention:** before a risky change on a remote firewall, take a hypervisor
snapshot if virtualised, download the configuration, keep a second independent
management path open, and remember that History gives you a one-click revert for
anything saved through the GUI.

## Symptom → likely cause

| Symptom | Look at first |
|---|---|
| New rule has no effect | Existing states; kill them selectively |
| Rule never matches | Wrong interface — filtering is on ingress |
| Port forward not working | Companion rule references the external address instead of the internal one |
| One VLAN has no internet | Manual outbound NAT missing a rule for that subnet |
| GeoIP alias matches nothing | MaxMind licence key not configured |
| URL table alias empty | Feed download failing — check the alias contents in the GUI |
| Traffic to a VPN leaves via WAN | Policy-routing rule matching before the local/VPN exception |
| Breaks only after failover | Service bound to a node address, or outbound NAT not using the CARP VIP |
| Change reverted by itself | Edited on the HA backup; config sync overwrote it |
| Both nodes master | CARP multicast blocked or duplicate VHID; on VMware check portgroup promiscuous / forged transmits / MAC changes |
| DNS stopped after a change | Two services competing for port 53, or a bad Unbound custom option |
| IPv6 address but no DNS | RA mode and DHCPv6 configuration disagree |
| VPN up, no traffic | Phase 2 selectors, missing `enc0` rules, or outbound NAT catching tunnel traffic |
| WireGuard peer unreachable one way | Allowed IPs overlap between peers, or missing persistent keepalive behind NAT |
| Service serves an expired certificate | ACME renewed without a restart action |
| Intermittent failures under load | State table limit — `pfctl -s info` |
| A GUI option is missing | Version difference — the page may have moved to MVC or been renamed |

## When to stop

Working from an exported configuration you can identify a likely cause and name
the command that would confirm it — but you cannot confirm it yourself. Present
the hypothesis, the confirming command, and what each outcome would mean, rather
than asserting a diagnosis the evidence does not support.
