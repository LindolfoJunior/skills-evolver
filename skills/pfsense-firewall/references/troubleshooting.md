# Troubleshooting

## The diagnostic order

Work down this list. Each step eliminates a whole class of causes, and skipping
ahead is what turns a ten-minute problem into an afternoon.

1. **Is it a state, or a new connection?** Existing sessions ignore new rules.
   `pfctl -s state | grep <ip>`.
2. **Does the packet reach the firewall?** Packet capture on the ingress
   interface. If nothing arrives, the problem is upstream — switching, VLAN
   tagging, routing, or the client.
3. **Which rule matched?** Firewall log filtered by source/destination, or
   `pfctl -vvsr` to see per-rule counters. A rule with zero evaluations is not
   being reached.
4. **Right interface?** Traffic is filtered where it *enters*. This is the single
   most common error.
5. **Was it translated?** Check NAT: inbound NAT happens before filtering, so the
   filter rule must reference the internal address.
6. **Where did it go out?** Policy routing on a rule overrides the routing table.
   Check for a matching rule with a gateway set before trusting `netstat -rn`.
7. **Did the reply come back?** Asymmetric routing shows as the request arriving
   and the reply being dropped as out-of-state.

## Packet capture

Diagnostics → Packet Capture, or from the shell:

```sh
tcpdump -ni <iface> host 10.11.105.20 and port 443
tcpdump -ni <iface> -s0 -w /tmp/cap.pcap host 10.11.105.20
tcpdump -ni pflog0                      # everything pf logged, live
```

`pflog0` is underused and extremely effective: it shows blocked packets with the
rule number that blocked them, in real time, without touching the GUI.

Capture on **both** the ingress and egress interfaces when the question is "does
it leave the firewall?". Seeing the packet arrive but not leave localises the
fault to the firewall itself; seeing it leave moves the investigation downstream.

## Firewall logs

Status → System Logs → Firewall. Points that save time:

- Only rules with logging enabled appear, **plus** the default deny. A silent
  drop with nothing in the log usually means a rule blocked it without logging —
  enable logging on the suspect rule temporarily.
- The log shows the rule ID; hovering/clicking resolves it to the actual rule.
- Default-deny entries are the useful ones: they tell you the traffic reached the
  firewall and no pass rule matched, which is a very different problem from
  traffic never arriving.
- The log is a ring buffer sized in System → Advanced. On a busy edge it can wrap
  in minutes — ship to a remote syslog before investigating an intermittent
  issue.

## Useful shell commands

```sh
pfctl -s rules                 # active filter rules
pfctl -vvsr                    # with per-rule counters and numbers
pfctl -s nat                   # active NAT
pfctl -s state | wc -l         # state count
pfctl -s info                  # state table limits and counters
pfctl -t <alias> -T show       # what an alias actually contains
pfctl -k <host>                # kill states for one host (surgical, safe)
pfctl -d                       # DISABLE the packet filter — last resort

ifconfig -a                    # interfaces, VLANs, lagg, VIPs
netstat -rn                    # routing table
netstat -i                     # interface counters, errors
arp -an / ndp -an              # L2 neighbours

vtysh -c "show ip route"       # FRR's view, if installed
swanctl --list-sas             # IPsec SAs

clog -f /var/log/filter.log    # follow the filter log (older versions)
tail -f /var/log/*.log
```

`pfctl -k <host>` is the surgical alternative to a full state reset: it clears
states for one address so a new rule takes effect, without dropping every other
connection through the firewall. Reach for it before Diagnostics → States → Reset.

## Lockout recovery

If you can still reach the console (physical, IPMI, hypervisor console):

| Option | Effect |
|---|---|
| 1 | Assign interfaces — fixes a wrong assignment |
| 2 | Set interface IP — restores management addressing |
| 3 | Reset webConfigurator password |
| 8 | Shell |
| 11 | Restart webConfigurator |
| 15 | Restore a recent configuration from `/cf/conf/backup/` |

From the shell, `pfSsh.php playback enableallowallwan` opens management access
temporarily. `pfctl -d` disables filtering entirely — it restores access and
removes all protection, so use it only with the box isolated or with someone
watching, and re-enable with `pfctl -e`.

**Prevention beats recovery.** Before a risky change on a remote firewall:

- Take a hypervisor snapshot if virtualised.
- Download the current `config.xml`.
- Schedule a reboot (`shutdown -r +10`) as a dead-man switch — if you keep
  access, cancel it; if you lose access, the box comes back on the saved config.
  Note this only helps if the change was not saved to `config.xml`.
- Keep a second, independent management path open (console, out-of-band, a
  session from a different network).

## Symptom → likely cause

| Symptom | Look at first |
|---|---|
| New rule has no effect | Existing states; `pfctl -k <host>` |
| Rule "looks right" but never matches | Wrong interface (filtering is on ingress) |
| Port forward not working | Filter rule referencing the external IP instead of the internal one |
| One VLAN has no internet, others fine | Manual outbound NAT missing a rule for that subnet |
| Everything slow after adding VLANs | VLAN hardware offload; disable in Advanced → Networking |
| Traffic to a VPN goes out the WAN | Policy-routing rule matching before the local/VPN exception |
| Works, then breaks after failover | Outbound NAT to node address instead of CARP VIP; service bound to node address |
| Change vanished overnight | Edited on the HA secondary; XMLRPC sync overwrote it |
| Both firewalls claim master | CARP multicast blocked, or duplicate VHID in one broadcast domain; on VMware check portgroup security settings |
| Intermittent connection failures under load | State table limit — `pfctl -s info` |
| Replies dropped as out-of-state | Asymmetric routing; consider `sloppy` state or fix the topology |
| DNS stopped after a change | Resolver and Forwarder both enabled, or a bad Unbound custom option |
| VPN up but no traffic | Phase 2 selectors, missing `enc0` rule, or NAT applied to tunnel traffic |
| Service serves an expired certificate | ACME renewed but no restart action attached |

## When to stop and escalate

Say so plainly when a problem needs access you do not have. Working from an
exported config, you can identify the likely cause and the exact command that
would confirm it — but you cannot confirm it yourself. Present the hypothesis,
the confirming command, and what the two possible outcomes mean, rather than
asserting a diagnosis that the evidence does not support.
