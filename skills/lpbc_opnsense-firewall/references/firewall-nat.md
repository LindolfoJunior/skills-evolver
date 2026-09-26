# OPNsense filtering and NAT

OPNsense generates a `pf` ruleset, with the same core semantics as pfSense. What
differs is the tooling around it: categories, richer aliases, an API, and
dummynet-only shaping.

## Evaluation order

Every user rule is emitted with `quick`, so it is **first match wins**:

1. Automatic rules — anti-lockout, anti-spoof, bogon/private blocking on WAN.
2. **Floating** rules, in order.
3. **Interface group** rules.
4. **Interface** rules for the interface the packet entered on.
5. Default deny.

A broad pass rule near the top of an interface's list voids everything below it.
When auditing, the question is "is there a pass rule above the block?", not "does
a block rule exist?".

## Direction

Traffic is filtered on the interface where it **enters** the firewall, inbound by
default. To allow LAN → DMZ, the rule goes on **LAN**. Replies are permitted by
state, never by a second rule. This is the most common source of "the rule looks
right but nothing happens".

## Aliases

OPNsense's alias system is materially richer than pfSense's, and leaning on it is
the difference between a maintainable ruleset and an unreadable one.

| Type | Contents |
|---|---|
| Host | IPs and FQDNs |
| Network | CIDRs |
| Port | Ports and ranges |
| MAC address | Partial or full MAC — matches on the local segment |
| Network group | A group of other alias objects |
| External | Populated from outside (by a script or API), not by the GUI |
| URL / URL Table (IPs) | Fetched lists, refreshed on a schedule |
| GeoIP | Countries/regions, using a MaxMind database you configure |
| BGP ASN | Every prefix announced by an autonomous system |
| Internal (automatic) | System-generated |

Notes:

- **GeoIP requires a MaxMind licence key** configured under Firewall → Aliases →
  GeoIP settings. Without it the alias exists and silently matches nothing —
  check this specifically when GeoIP rules "do not work".
- **BGP ASN** aliases are the clean way to allow or block a whole provider, and
  have no pfSense equivalent worth mentioning.
- **External** aliases are how you integrate a threat feed or an automation
  system without giving it rule-editing rights: the script fills the alias, the
  ruleset stays untouched.
- Aliases can nest via Network group.
- Live contents: `pfctl -t <alias> -T show`. The GUI also shows the resolved
  contents from the alias list, which is the fastest check that a URL table
  actually downloaded.

## Categories

Rules can be tagged with one or more **categories**, and the rule list filtered
by them. There is no pfSense equivalent. On a firewall with hundreds of rules
this is what makes the set navigable — group by tenant, by purpose, by change
ticket. Recommend it during any rebuild; the cost is a text field and the payoff
is every future audit.

## NAT

### Port forwards

Rewrite the destination of inbound traffic. Filter rules are evaluated **after**
translation, so the companion rule references the **internal** address and port.
The forward can auto-create its rule, or you can manage it manually.

### Outbound NAT

Modes: **Automatic**, **Hybrid**, **Manual**, **Disabled** — same meanings as
pfSense. Manual means your rules are the only outbound NAT; a segment with no
rule silently loses outbound connectivity while everything else works.

OPNsense 26.7 migrated Outbound NAT to the new **Source NAT** architecture,
aligning it with the rest of the MVC firewall. The concepts are unchanged; the
page and the underlying config location are not. Check which one the installed
version presents before giving click-by-click instructions.

On an HA pair, outbound NAT must translate to the **CARP VIP**, not the node
address, or sessions break on failover.

### One-to-one and NPTv6

Direct equivalents of the pfSense features. NPTv6 maps prefixes for IPv6 and does
no port translation — firewall rules do all the security work.

### NAT reflection

Available, and still worse than split-horizon DNS. When someone needs internal
hosts to reach a service by its public name, configure a host override in Unbound
first and reach for reflection only when the resolver is not yours to control.

## States

- Rule changes do not affect existing connections. Firewall → Diagnostics →
  States lets you filter and kill selected states, which is far better than a
  blanket reset — resetting all states drops every connection through the box,
  including your own session.
- `pfctl -k <host>` from the shell kills states for one address.
- State type defaults to keep-state; `sloppy` relaxes TCP sequence checking and
  is the standard accommodation for asymmetric routing.
- Check limits under Firewall → Settings → Advanced, and current usage with
  `pfctl -s info`, before blaming rules for intermittent failures under load.

## Shaping

All shaping is **dummynet**: pipes (bandwidth), queues (weighted sharing within a
pipe), and shaper rules that classify traffic into them. There is no ALTQ.

- A pipe sets a rate; a queue divides a pipe between flows by weight; a rule
  decides what lands where.
- Migrating pfSense **limiters** is conceptually direct — they were dummynet too.
- Migrating pfSense **ALTQ queues** requires a redesign, since the mechanism does
  not exist here.
- Shaper rules are evaluated separately from filter rules; traffic can be passed
  by the filter and still be shaped, or shaped and still blocked.

## Reading the generated ruleset

```sh
pfctl -s rules            # active filter rules, in order
pfctl -vvsr               # with per-rule counters — a zero-count rule is unreached
pfctl -s nat              # active NAT
pfctl -s state            # state table
pfctl -t <alias> -T show  # live alias contents
```

`pfctl -vvsr` settles most rule disputes: a rule with zero evaluations is not
being reached, which distinguishes "wrong rule" from "wrong interface" from
"something above it matched first".

The GUI's **Firewall → Log Files → Live View** is unusually good — filterable in
real time by interface, action, address and port, with the matching rule shown.
Reach for it before dropping to the shell.
