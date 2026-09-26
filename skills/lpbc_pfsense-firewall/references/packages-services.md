# Packages and services

Packages extend pfSense and store their configuration under
`<installedpackages>`, each with its own ad-hoc schema. Enumerating that
element's children is the fastest way to learn what a firewall really does —
and it is the part of a config most likely to block a migration, since package
availability differs between pfSense and OPNsense.

## Inventory first

`<installedpackages>` contains both the package **registry** entries and the
package **configuration** trees, so the child names look redundant
(`snort` and `snortglobal`, `frr` and `frrbgp`). Group them by product before
reporting.

## Security and inspection

### Snort

pfSense's long-standing IDS/IPS package.

- `<snortglobal><rule>` — one entry per monitored interface, with rule
  categories, block settings and IPS mode.
- **`blockoffenders` off** means detection only. Many deployments run in this
  mode indefinitely; say so plainly rather than describing the box as "protected
  by IPS".
- `ips_mode_legacy` uses the legacy blocking module; `ips_mode_inline` uses
  netmap inline mode, which is faster but incompatible with some NIC drivers and
  with certain virtualisation setups.
- Rule sources: Snort VRT (paid/registered), Emerging Threats Open, Snort GPLv2.
  A subscription that lapsed means rules are frozen at that date — check the last
  update timestamp.
- **Pass lists** must include management networks, monitoring systems and CARP
  peers, or blocking mode will eventually lock you out or break HA.
- Snort is CPU-hungry and inspects only the interface it is attached to.
  Attaching it to a WAN sees pre-NAT addresses; attaching it to LAN sees internal
  ones. Neither is wrong, but alerts read very differently.

**Migration note:** OPNsense has **no Snort package**. Any Snort deployment must
be rebuilt on Suricata, which uses the same Emerging Threats rule format but
different category names, different blocking implementation and a different
tuning workflow.

### Suricata

Also available on pfSense, and the direct equivalent of OPNsense's built-in IDS.
Multi-threaded, supports inline IPS via netmap. If a migration to OPNsense is
planned, moving from Snort to Suricata **on pfSense first** de-risks it — one
change at a time, with the old platform still available for rollback.

### Zeek

Network security monitoring — protocol logging and analysis, not blocking.
No official OPNsense equivalent. Where Zeek is in use, the migration options are
running it on a separate host fed by a SPAN/mirror port, or dropping the
capability. Raise this early; it is a capability gap, not a configuration
detail.

### pfBlockerNG

DNS and IP blocklists, GeoIP blocking, DNSBL. Widely used and with **no direct
OPNsense equivalent** — the same outcomes are assembled there from Unbound
blocklists, URL-table aliases and GeoIP aliases. Inventory the feeds and the
custom allow/deny lists before any migration; the feeds are easy to recreate, the
hand-maintained exceptions are not.

## Traffic delivery

### HAProxy

L4/L7 reverse proxy and load balancer: frontends (`ha_backends` in the schema —
confusingly named), backends (`ha_pools`), ACLs, actions and certificates.

- Frontends bind to an address and port, usually a **CARP VIP** on an HA pair.
  Binding to a node address breaks the service on failover.
- TLS termination pulls certificates from the pfSense certificate manager by
  `refid`; ACME renewals need a HAProxy restart action to take effect.
- Health checks determine backend availability; a missing check means traffic is
  sent to dead servers.
- HAProxy exists on OPNsense too (`os-haproxy`) with a comparable but not
  identical UI. Configuration must be re-entered, not imported — but the
  underlying concepts and the generated `haproxy.conf` map closely, so exporting
  the running config from the pfSense box is the best migration input.

### ACME

Let's Encrypt client. Verify: the validation method (DNS-01 works behind a
firewall and for internal names; HTTP-01 requires inbound reachability), the
renewal schedule, and the **restart actions** attached to each certificate.
Renewal without a restart action is the standard way to serve an expired
certificate from a valid one on disk.

## Monitoring and telemetry

Common stack seen on production boxes: `node_exporter` (Prometheus),
`telegraf` (InfluxDB), `zabbix-agent`, `vnstat`, `Traffic Totals`, plus syslog
shipping.

- All of these have OPNsense equivalents (`os-node_exporter`, `os-telegraf`,
  `os-zabbix-agent`, `os-vnstat`), so the metrics pipeline usually survives a
  migration — but **metric names and dashboards change**, and historical RRD data
  does not carry over.
- Verify what actually alerts. A firewall with five telemetry agents and no alert
  on CARP state or certificate expiry is instrumented, not monitored.
- Syslog to a remote collector is the one telemetry decision worth insisting on
  before any risky change: local logs are lost on a reinstall, and a migration is
  exactly when you want the old logs.

## Platform and operations

- **Open-VM-Tools / vmware-kmod** — guest integration on VMware. Confirms a
  virtual platform, which changes CARP advice (portgroup security settings) and
  makes snapshots available as a rollback mechanism. A pre-change snapshot of both
  HA nodes is the cheapest safety net available; recommend it whenever it exists.
- **Shellcmd** — runs arbitrary commands at boot. Always read what it runs: it is
  where undocumented workarounds hide (sysctls, routes, interface tweaks), and
  those workarounds must be reproduced after any rebuild. On OPNsense the
  equivalent is a script under `/usr/local/etc/rc.syshook.d/`.
- **Backup / Backup Files-Dir** — backs up extra files beyond `config.xml`.
  Whatever it backs up is, by definition, state that lives outside the config and
  therefore does not survive a restore on its own. Enumerate it.
- **Cron** (`<cron>`) — scheduled jobs, including package-installed ones. Custom
  entries are another hiding place for undocumented behaviour.
- **SNMP** (`<snmpd>`) — check the community string is not `public` and that the
  daemon is not bound to a WAN address.

## Reporting on packages

For each package, answer three things:

1. What does it do **here** — not in general, but with this configuration
   (which interfaces, which mode, blocking or not).
2. Is it actually in use, or installed and idle? Idle packages are removable and
   should not shape a migration plan.
3. Does an equivalent exist on the target platform, and is the configuration
   portable, re-creatable, or lost?

That third answer is what turns a package list into a migration decision.
