# Migrating from pfSense to OPNsense

## The first thing to say out loud

**There is no supported configuration import.** OPNsense shipped a pfSense
config importer many years ago; it was removed, and the two schemas have diverged
far enough since that resurrecting it is not viable. The root element differs
(`<pfsense>` vs `<opnsense>`), package configuration is entirely different, and
services that look identical store their settings under different names.

Third-party converters exist. They can save typing on the mechanical parts —
aliases, simple rules — but they cannot resolve interface assignments, VIP
bindings, PKI references or package configuration, which is where the real work
is. Treat any converter output as a **draft to be reviewed line by line**, never
as a migration. If you use one, say clearly in the plan which parts were
machine-generated and therefore need verification.

So the honest framing: this is a **rebuild guided by an inventory**, not a
migration. Plan it that way and it goes well; plan it as a restore and it fails
at 2 a.m.

## Step 0 — Inventory

Run the pfSense audit script (in the `pfsense-firewall` skill) against a fresh
backup:

```bash
python scripts/pfsense_config_audit.py <config.xml> --format markdown
```

It produces the interface/VLAN/VIP/gateway/rule/NAT/VPN/PKI/package inventory and
a **migration flags** section listing the items that need decisions rather than
transcription. Everything below assumes you have that inventory in hand.

Answer these before touching anything:

1. What is the **rollback plan**, and how long is the window?
2. Which capabilities have **no equivalent** and therefore need a decision from
   the business, not from engineering?
3. Is this a **like-for-like rebuild** or a redesign? Doing both at once is the
   most common way these projects go badly — every problem becomes ambiguous
   between "migration bug" and "new design". If changes are wanted, land the
   rebuild first, then change.

## Terminology and menu mapping

| pfSense | OPNsense |
|---|---|
| System → Package Manager | System → Firmware → Plugins |
| Services → DNS Resolver | Services → Unbound DNS |
| Services → DNS Forwarder | Services → Dnsmasq DNS & DHCP |
| Firewall → Virtual IPs | Interfaces → Virtual IPs |
| System → High Avail. Sync | System → High Availability → Settings / Status |
| Status → System Logs → Firewall | Firewall → Log Files → Live View |
| Diagnostics → Packet Capture | Interfaces → Diagnostics → Packet Capture |
| Diagnostics → States | Firewall → Diagnostics → States |
| Status → Gateways | System → Gateways → Status |
| Gateway **Tier** | Gateway **Priority** (lower is preferred, same idea) |
| Status → Monitoring (RRD) | Reporting → Health / Insight (NetFlow) |
| Firewall → Traffic Shaper (ALTQ + Limiters) | Firewall → Shaper (dummynet pipes/queues/rules only) |
| System → Cert. Manager | System → Trust → Authorities / Certificates |
| Diagnostics → Backup & Restore | System → Configuration → Backups / History |

## Feature-by-feature

### Transcribes cleanly

| Item | Notes |
|---|---|
| Interfaces, VLANs, LAGG | Same FreeBSD primitives. Recreate by hand; assignment names will differ |
| Aliases | OPNsense has *more* types (GeoIP, BGP ASN, MAC, External, nested network groups). Bulk-loadable via the API |
| Filter rules | Same `pf` semantics, first-match-wins, same direction model |
| Port forwards, 1:1 NAT, NPTv6 | Direct equivalents |
| Static routes | Direct equivalent |
| CARP VIPs | Same mechanism; VHIDs and skews carry over conceptually |
| Unbound | Same daemon. Custom options transfer nearly verbatim |
| OpenVPN | Same daemon; OPNsense also has a newer "Instances" model alongside the legacy one |
| IPsec | Same strongSwan; OPNsense has both legacy and the newer connections model |
| Certificates and CAs | Importable as PEM. Export from pfSense first — see below |
| Monitoring agents | `os-telegraf`, `os-node_exporter`, `os-zabbix-agent`, `os-vnstat` all exist |

### Needs redesign

| Item | Why |
|---|---|
| **Snort** | Does not exist on OPNsense. Rebuild on **Suricata** — same ET rule format, different category names, different blocking model, separate tuning |
| **ALTQ traffic shaper** | OPNsense has no ALTQ. All shaping is dummynet pipes + queues + rules. Limiters map over conceptually; ALTQ queues must be re-thought |
| **pfBlockerNG** | No equivalent. Reassemble from Unbound blocklists (DNSBL), URLTable aliases (IP feeds) and GeoIP aliases. The feeds are easy; the hand-maintained allow-list exceptions are the real work |
| **FRR** | `os-frr` exists but the configuration model differs. BGP/OSPF must be re-entered, and prefix-lists/route-maps re-expressed |
| **HAProxy** | `os-haproxy` exists with a different UI. Export the running `haproxy.conf` from pfSense as the source of truth and rebuild against it |
| **Shellcmd** | No plugin equivalent. Boot-time commands go in `/usr/local/etc/rc.syshook.d/<stage>/` |
| **ISC dhcpd** | Deprecated on OPNsense 26.1 and EOL upstream. Target **Kea** or **Dnsmasq**; static mappings must be re-entered |

### No equivalent — needs a decision

| Item | Options |
|---|---|
| **Zeek** | Run it on a separate sensor host fed by a SPAN/mirror port, or drop the capability. Raise this with whoever relies on the logs |
| **RRD history** | Graph history does not transfer. Export anything needed for reporting before cutover |
| **Firewall/system logs** | Not transferable. If you have no remote syslog, set one up *before* the migration — you will want the old logs during it |

## Order of work

Rebuild on new hardware or new VMs, in parallel with production. Never in place:
an in-place reinstall means the rollback is "restore pfSense from backup and
reboot", with the outage lasting as long as the restore.

1. **Stand up the target** at the current OPNsense version, on the same platform
   (if the pfSense pair is virtual, keep the target virtual — it preserves the
   snapshot-based rollback).
2. **Interfaces, VLANs, LAGG.** Match the pfSense assignment *order* if you can;
   it makes every later comparison easier. Record the mapping
   `pfSense optN → OPNsense optM` in a table — you will need it constantly.
3. **PKI.** Export CAs and certificates from pfSense (System → Cert. Manager →
   export cert + key) and import into System → Trust. Do this early: VPNs,
   HAProxy and the WebGUI all reference certificates, and re-issuing them means
   re-distributing client configs. Certificates near expiry should be **renewed
   before** the migration, not during it.
4. **Aliases.** Load them in bulk via the API (`references/api-automation.md`) —
   this is the single biggest time saver, and mechanical enough to be safe.
5. **Virtual IPs**, with the same addresses and VHIDs. Plan skews: primary 0,
   secondary 100.
6. **Gateways and gateway groups.** Note that OPNsense uses *Priority* where
   pfSense used *Tier*, and that monitoring must source from the CARP VIP on an
   HA pair.
7. **Filter rules and NAT.** Work interface by interface, in order, and keep the
   pfSense rule descriptions verbatim — matching descriptions make the two
   rulesets diffable, which is the only practical way to verify a several-hundred
   rule migration.
8. **Services**: DNS, DHCP, then VPN instances one at a time.
9. **Routing daemons** (FRR) — but keep them **shut down** until cutover.
   A second router announcing the same prefixes into production is an outage.
10. **HA**: build the second node, then enable sync from the primary. Do this
    last, so you are not replicating a half-finished configuration.
11. **Monitoring and syslog**, so the cutover is observable.

## Verification before cutover

Do not cut over on the basis that the configuration "looks right".

- **Rule count and shape**: compare the audit inventory's per-interface rule
  counts against the new box. A missing interface is obvious this way and
  invisible by eye.
- **Port forwards**: every forward, its target, and whether the companion rule is
  linked, `pass`, or unassociated. This is your external attack surface — verify
  it item by item.
- **Outbound NAT**: with Manual mode, walk every source network in the inventory
  and confirm a rule exists. This is the highest-frequency migration outage.
- **VPN**: bring up each tunnel against a test client before cutover. For
  road-warrior servers, confirm an actual client profile connects and routes —
  eight servers means eight tests, not one.
- **Certificates**: confirm each service presents the certificate you expect.
- **Failover**: test CARP failover on the *new* pair before it carries traffic.

## Cutover

Have written, in advance: the exact steps, the verification checks, the rollback
trigger ("if X is not working by T+30, we roll back"), and who decides.

A low-risk sequence for an HA pair:

1. Freeze changes on pfSense. Take a final backup and a final inventory run.
2. Diff that inventory against the one the build was based on — anything that
   changed during the build is a gap in the new box.
3. Move one segment at a time if the topology allows (change the gateway VIP
   owner per VLAN). If it must be all-at-once, do it in a window with the
   pfSense pair powered on and ready to take the VIPs back.
4. Bring up FRR last and watch adjacencies and received/advertised prefixes
   before trusting them.
5. Keep the pfSense pair intact and powered off — not deleted — for at least one
   full business cycle. The cost of the storage is nothing next to the cost of
   having no rollback.

## Rollback

Rollback must be a *decision*, not an improvisation. For a parallel-build
migration it is: shut down the OPNsense pair, power on the pfSense pair, confirm
CARP masters and gateway status. That works only if nothing about the pfSense
configuration was changed during the migration — which is why the change freeze
in step 1 matters.

If DHCP leases and DNS records were served by the new box for a while, expect a
tail of clients holding stale leases after a rollback. Shorten lease times before
cutover to shrink that tail.

## Things that surprise people

- **VIP internal IDs differ.** Anything bound to `_vip<hash>` on pfSense (IPsec
  phase 1, gateway monitors, HAProxy frontends, 1:1 NAT) must be re-bound by hand
  on OPNsense, and a wrong binding fails only during failover.
- **OpenVPN device numbering.** `ovpnsN` follows the instance ID; recreate the
  instances in the same order or the interface assignments shift, silently
  attaching rules to the wrong tunnel.
- **`enc0` rules.** IPsec traffic filtered on pfSense's IPsec tab needs the
  equivalent rules on OPNsense, and they are easy to miss because they are not
  attached to a visible interface.
- **Rule categories.** OPNsense's category tagging has no pfSense equivalent.
  Adding categories during the rebuild costs almost nothing and makes a large
  ruleset navigable afterwards — a rare case where deviating from like-for-like
  is worth it.
- **The API changes the economics.** Aliases, and to a degree rules, can be
  loaded programmatically. For a config with dozens of aliases this turns a
  day of typing into a script. See `references/api-automation.md`.
- **Config history with diffs.** OPNsense keeps every saved revision with a
  visual diff and one-click revert. During a rebuild this is the fastest way to
  answer "what did I just change?".
