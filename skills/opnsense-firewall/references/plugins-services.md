# Plugins and services

Plugins install from **System → Firmware → Plugins** and are named `os-*`.
Unlike pfSense packages, most are maintained in the OPNsense plugins repository
with a consistent review process, and `opnsense-revert` can roll an individual
one back.

## Intrusion detection

### Suricata (built in)

**Services → Intrusion Detection**. Not a plugin — part of the base system.

- Attach to interfaces. Attaching to a WAN sees pre-NAT addresses; attaching
  internally sees real client addresses. Alerts read very differently — pick
  deliberately and document which.
- **IPS mode** requires netmap and turns detection into blocking. Without it
  enabled, the box is an IDS: it alerts and passes traffic. Describe it
  accurately — "we run Suricata" is not "we block attacks".
- Rulesets: Emerging Threats Open, ET Pro, Abuse.ch and others, selected per
  category and updated on a schedule. Verify the schedule actually runs; a frozen
  ruleset ages badly.
- **Tuning** is the real work. Start in IDS mode, watch alerts for a period, then
  disable noisy signatures or move to blocking selectively. Turning on blocking
  with untuned rules breaks production and destroys confidence in the tool.
- Always exclude management, monitoring and HA networks before enabling
  blocking, or you will eventually lock yourself out or break failover.
- Multi-threading improved in recent releases, but inspection is still the most
  CPU-hungry thing on the box. Size accordingly.

**Migrating from Snort**: the ET rule format is shared, so signatures carry over,
but category names, the blocking mechanism and the tuning state do not. Treat the
suppression/disable list as something to rebuild through observation rather than
transcribe. Moving Snort → Suricata *on pfSense first* is a good way to
de-risk this, since it separates the IDS change from the platform change.

### Zenarmor (`os-sensei`)

Third-party application-aware filtering: L7 application control, web categories,
per-user policies, reporting. Freemium — the useful tiers are commercial, and it
has its own database and resource requirements. Legitimate choice, but it is a
product decision, not a configuration one; flag the licensing when it comes up.

### Zeek

**No OPNsense plugin.** Where a pfSense box ran Zeek, the options are a separate
sensor host fed by a SPAN/mirror port, or accepting the capability loss. This is
a decision for whoever consumes the logs, and it should be raised early in a
migration rather than discovered at cutover.

## Traffic delivery

### HAProxy (`os-haproxy`)

Reverse proxy and load balancer: real servers, backend pools, public services
(frontends), conditions and rules, and TLS termination.

- Frontends bind to an address — the **CARP VIP** on an HA pair.
- Certificates come from System → Trust; ACME renewals need a restart action to
  take effect.
- Health checks decide backend availability; without them, traffic goes to dead
  servers.
- Migrating from pfSense HAProxy: the UIs differ but both generate
  `haproxy.conf`. **Export the running config from the pfSense box** and rebuild
  against it — that is the reliable source of truth, far better than comparing
  screenshots.

### Nginx (`os-nginx`)

Alternative reverse proxy with a WAF (ModSecurity-style rules). Heavier than
HAProxy for pure load balancing, better when you want application-layer filtering
in the same component.

### ACME client (`os-acme-client`)

Let's Encrypt and other ACME CAs. Verify validation method, renewal schedule and
**automations** (service restarts) — the last is what people forget.

## Monitoring and telemetry

`os-telegraf`, `os-node_exporter`, `os-zabbix-agent`, `os-vnstat`,
`os-net-snmp`. All have direct pfSense counterparts, so a metrics pipeline
usually survives a migration — but **metric names and dashboards change**, and
historical RRD data does not transfer. Export anything needed for reporting
before cutover.

Built in, and worth using:

- **Reporting → Insight** — NetFlow-based traffic analysis, per interface and
  per host. Answers "what is using the bandwidth" without extra tooling.
- **Reporting → Health** — RRD-style system and interface graphs.
- **Firewall → Log Files → Live View** — real-time, filterable, showing the
  matching rule. The best first stop for any "why was this blocked" question.

**Remote syslog** (System → Settings → Logging / Logging targets) is the one
telemetry decision worth insisting on before any risky change: local logs vanish
on a reinstall, and a migration is exactly when the old logs matter.

## Routing and network services

- **`os-frr`** — dynamic routing. See `routing-multiwan-frr.md`.
- **`os-dyndns` / built-in dynamic DNS** — for dynamic WAN addresses.
- **`os-upnp`**, **`os-igmp-proxy`**, **`os-relayd`** — niche; audit whether they
  are actually used before carrying them into a rebuild.

## Boot-time commands

There is no Shellcmd plugin. Commands that must run at boot go in
`/usr/local/etc/rc.syshook.d/<stage>/<NN-name>` (stages include `early`,
`start`, `carp`). Two things follow:

- These scripts are **not in `config.xml`** and therefore **not in a
  configuration backup**. Whatever lives there must be version-controlled
  elsewhere or it is lost on a rebuild.
- When migrating from pfSense, read every Shellcmd entry on the old box. It is
  where undocumented workarounds hide — sysctls, routes, interface tweaks — and
  they must be reproduced deliberately.

The `carp` hook stage is genuinely useful: it runs on CARP state transitions,
which is how you script "start this only on the master".

## Reporting on plugins

For each, answer:

1. What does it do **here** — which interfaces, which mode, blocking or not.
2. Is it in use, or installed and idle? Idle plugins should not shape a plan.
3. On a migration: does an equivalent exist, and is the configuration portable,
   re-creatable, or lost?

That third answer is what turns a plugin list into a decision.
