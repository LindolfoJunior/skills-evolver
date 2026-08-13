# DNS and DHCP

## The two DNS services

| Service | Daemon | Config element | Role |
|---|---|---|---|
| **DNS Resolver** | Unbound | `<unbound>` | Validating recursive resolver. The default |
| **DNS Forwarder** | dnsmasq | `<dnsmasq>` | Simple forwarder. Legacy |

They both want port 53 — **only one can run** unless you move one to another
port. "DNS stopped working after I enabled the forwarder" is almost always this.

### Unbound

- **Resolving vs forwarding.** By default Unbound resolves from the root servers.
  With `<forwarding>` enabled it forwards to the servers in
  System → General Setup. Forwarding is required when upstream filtering or a
  corporate resolver must be used; resolving is better for privacy and removes a
  dependency.
- **DNSSEC** is on by default. It breaks against upstreams that mangle responses —
  if enabled *and* forwarding to a resolver that does not support it, everything
  fails intermittently.
- **Host overrides** (`<hosts>`) and **domain overrides** (`<domainoverrides>`)
  implement split-horizon DNS. This is the correct alternative to NAT reflection:
  internal clients resolve the internal address directly.
- **Network Interfaces / Outgoing Interfaces** control what Unbound listens on.
  On an HA pair, listen on the **CARP VIP** so clients keep resolving after
  failover. Listening on "All" also binds the node address, which clients may
  cache — pin it explicitly.
- **DNS over TLS** upstream: configure via custom options
  (`forward-tls-upstream: yes` plus `forward-addr` entries with the server name).
  It only encrypts the firewall→upstream leg; client→firewall stays plaintext.
- `Register DHCP leases in the DNS Resolver` makes dynamic clients resolvable.
  Convenient, and it makes Unbound restart on lease changes — on a busy network
  that causes visible resolution stalls. Prefer static mappings for anything that
  matters.
- Custom options go in a free-text box and are passed to Unbound verbatim; a
  syntax error there prevents the service from starting, with the reason only in
  the Resolver log.

## DHCP

Three possible daemons, depending on version:

| Daemon | Status |
|---|---|
| **ISC dhcpd** | The historical default. **End of life upstream** — no fixes, no security patches |
| **Kea DHCP** | ISC's successor. Default in pfSense CE 2.8.0; feature parity (HA, DNS registration, custom config, DHCPv6-PD) reached in pfSense Plus 25.07 |
| **dnsmasq DHCP** | Available where dnsmasq is used as forwarder |

Guidance: target **Kea** for anything new, and treat a remaining ISC deployment
as debt with a deadline. When advising a migration, check that the specific
features in use — failover/HA peering, custom option definitions, per-host
option overrides, DDNS registration — exist in the Kea implementation on the
*installed version*, because parity arrived incrementally.

### Configuration structure

`<dhcpd>` has one child per interface (`<lan>`, `<opt4>`…), each with range,
options, and `<staticmap>` entries. `<dhcpdv6>` mirrors it for IPv6.

Points that matter:

- **Static mappings** live inside the interface's scope. Moving a subnet means
  rewriting them; export them before any renumbering.
- A scope on an interface with no DHCP-relevant rules still hands out leases —
  DHCP is not filtered by the interface ruleset in the way people expect, since
  it is handled before normal filtering on the local segment.
- **DHCP relay** (`<dhcrelay>`) and a local DHCP server on the same interface are
  mutually exclusive.
- On an HA pair, ISC dhcpd uses explicit **failover peering** between the two
  nodes; Kea has its own HA hooks. Either way, both nodes must be configured, the
  scope must be split or shared consistently, and the DNS/gateway options must
  point at the **CARP VIP**, not at a node address. Handing clients a node
  address as their gateway is a failure that only appears during failover.

### IPv6

- **DHCPv6** assigns addresses; **Router Advertisements** (RA) tell clients how to
  behave. Both usually need configuring; RA mode (`Assisted`, `Managed`,
  `Unmanaged`, `Stateless DHCP`) determines whether clients use SLAAC, DHCPv6, or
  both. Mismatched RA mode and DHCPv6 config is the standard reason "IPv6 gets an
  address but no DNS".
- **Prefix delegation** from the ISP (DHCPv6-PD) makes internal prefixes change
  when the WAN reconnects, which breaks static firewall rules. The alternatives
  are a static assignment from the provider or ULA addressing internally with
  **NPt** at the edge — the latter is why `<npt>` entries appear alongside ULA
  (`fc00::/7`) addressing.
- RA must advertise the **CARP VIP** as the router on an HA pair.

## Auditing DNS/DHCP

Questions worth answering explicitly:

1. Which resolver is authoritative for internal names, and what happens to name
   resolution if the firewall reboots?
2. Are any scopes still on ISC dhcpd?
3. Do DHCP options hand out node addresses instead of CARP VIPs?
4. Are static mappings documented anywhere other than inside the firewall?
5. Is split-horizon DNS in place, or is NAT reflection compensating for its
   absence?
6. For IPv6: is the internal prefix stable, and do rules depend on it?
