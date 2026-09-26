# DNS and DHCP

This area has moved more than any other in recent releases. State the version
before giving instructions.

## The provider landscape

| Release | State |
|---|---|
| ≤ 25.1 | ISC dhcpd default; Kea and Dnsmasq available |
| **25.7** | **Dnsmasq becomes the default DHCP provider** |
| **26.1** | **Legacy ISC dhcpd deprecated and moved to a plugin.** Dnsmasq and Kea are the supported DHCP / DNS / RA providers |

ISC dhcpd is end-of-life upstream — no fixes, no security patches. Any remaining
deployment is debt with a deadline, and a migration is the natural moment to
retire it.

## Choosing between Kea and Dnsmasq

| | Kea | Dnsmasq |
|---|---|---|
| Origin | ISC's official successor to dhcpd | Lightweight DNS+DHCP+RA in one |
| Scale | Designed for large deployments, structured config, hooks | Small to medium networks |
| HA | Has HA support | No peer failover in the same sense |
| DNS | DHCP only — pair with Unbound | Also a DNS forwarder, with DHCP/DNS integration |
| RA | Supported | Supported |
| Best for | HA pairs, many scopes, structured requirements | Simple networks, or where DHCP↔DNS coupling is wanted |

For an HA pair with several scopes, **Kea + Unbound** is the sensible default.
For a small network wanting hostnames to resolve automatically with minimal
moving parts, **Dnsmasq** alone is a legitimate choice.

Whichever you pick, static mappings must be **re-entered** when migrating — they
live inside the provider's own configuration and do not transfer between
providers, let alone between platforms. Export them before starting; they are
tedious to reconstruct and nobody has them written down elsewhere.

## Unbound

**Services → Unbound DNS**. The default resolver, and the DNS answer for most
deployments.

- **Resolving vs forwarding**: by default it resolves from the root servers.
  Query Forwarding sends everything to configured upstreams instead — required
  when upstream filtering or a corporate resolver must be used.
- **DNS over TLS** is configured natively (Query Forwarding with TLS), not by
  hand-writing options. It encrypts firewall→upstream only; client→firewall stays
  plaintext.
- **Blocklists** are built in (Unbound → Blocklist) with curated feeds plus
  custom entries. Together with URLTable and GeoIP aliases this is what replaces
  pfBlockerNG — the feeds are easy to recreate, the hand-maintained allow-list
  exceptions are the part that takes real work.
- **Overrides** implement split-horizon DNS: the correct alternative to NAT
  reflection whenever you control the resolver.
- **Listen interfaces**: on an HA pair, bind to the **CARP VIP** so resolution
  survives failover. Binding to "all" also binds node addresses, which clients
  may cache.
- **DNSSEC** is on by default and breaks against upstreams that mangle responses —
  a common cause of intermittent failures when forwarding is also enabled.
- Custom options are passed to Unbound verbatim; a syntax error prevents the
  service from starting, with the reason only in the service log.

## Dnsmasq

**Services → Dnsmasq DNS & DHCP**. Since 24.7/25.x it provides DNS forwarding,
DHCP and RA in one service, which is why it became the default DHCP provider.

Useful when you want leases to be resolvable automatically without wiring
Unbound and a separate DHCP server together. Less appropriate when you need
Unbound's validation, blocklists or DoT — in which case run Unbound for DNS and
Kea for DHCP.

Running Dnsmasq for DNS **and** Unbound at once means two daemons wanting port
53. Only one can bind it. "DNS stopped working after I enabled X" is almost
always this.

## Kea DHCP

**Services → Kea DHCP**. Subnets, pools, reservations, option data, and HA peer
configuration.

- Reservations replace ISC's static mappings, keyed by MAC.
- Option data is set per subnet or per reservation using Kea's option names,
  which differ from ISC's — budget time for the translation on a config with
  many custom options.
- **HA** is configured explicitly with peer definitions. Both nodes must be
  configured; enabling the service on both without HA configuration gives you two
  independent servers handing out overlapping leases.
- DHCP options must point at the **CARP VIP** for gateway and DNS on an HA pair.
  Handing clients a node address as their gateway is a failure that only appears
  during failover.

## IPv6

- **DHCPv6** assigns addresses; **Router Advertisements** tell clients how to
  behave. RA mode (Assisted / Managed / Unmanaged / Stateless) determines whether
  clients use SLAAC, DHCPv6 or both. A mismatch between RA mode and DHCPv6
  configuration is the standard reason "IPv6 gets an address but no DNS".
- **Prefix delegation** from an ISP makes internal prefixes change on WAN
  reconnect, breaking static rules. The alternatives are a static allocation or
  internal ULA addressing with **NPTv6** at the edge — which is why NPTv6
  mappings and `fc00::/7` addressing usually appear together.
- RA must advertise the **CARP VIP** as the router on an HA pair.

## Auditing

1. Which service is authoritative for internal names, and what breaks if the
   firewall reboots?
2. Are any scopes still on the deprecated ISC plugin?
3. Do DHCP options hand out node addresses instead of CARP VIPs?
4. Are static mappings/reservations documented anywhere outside the firewall?
5. Is split-horizon DNS in place, or is NAT reflection compensating?
6. For IPv6: is the internal prefix stable, and do rules depend on it?
