# pfSense filtering and NAT

pfSense generates a `pf` ruleset. Understanding the generated ruleset — not the
GUI table — is what lets you answer "why was this packet dropped" reliably.

## Contents

- [Evaluation order](#evaluation-order)
- [The direction trap](#the-direction-trap)
- [Aliases](#aliases)
- [Floating rules](#floating-rules)
- [NAT](#nat)
- [Order of NAT vs filtering](#order-of-nat-vs-filtering)
- [States](#states)
- [Policy routing inside rules](#policy-routing-inside-rules)
- [Limiters and shaping](#limiters-and-shaping)
- [Reading the generated ruleset](#reading-the-generated-ruleset)

## Evaluation order

pfSense emits every user rule with `quick`, so the ruleset is **first match
wins**, unlike hand-written `pf` which is last-match-wins. Order:

1. **Automatic rules** — anti-lockout, anti-spoofing (`antispoof`), block private
   /bogon networks on WAN if enabled, and the implicit allow for established
   states.
2. **Floating rules**, in listed order. A floating rule with `quick` unset does
   *not* stop evaluation — it only sets state/marks and continues.
3. **Interface group rules** (rules on a group apply to all member interfaces).
4. **Interface rules**, in listed order, for the interface the packet entered on.
5. **Default deny.** Anything not matched is dropped and logged as
   "Default deny rule IPv4/IPv6".

The practical consequence: a broad pass rule near the top of an interface's list
makes every rule below it decorative. When auditing, the question is never "is
there a block rule?" but "is there a pass rule above it?".

## The direction trap

Rules are evaluated on the interface where the packet **enters the firewall**,
in the **inbound** direction by default.

- To allow LAN hosts to reach the DMZ, the rule goes on **LAN**, with destination
  DMZ — not on DMZ.
- The DMZ interface tab filters traffic *originating in* the DMZ.
- Reply traffic is permitted by the state, not by a rule. You never need a
  matching "return" rule.

This single misconception accounts for most "the rule looks right but nothing
works" reports. When a user shows you a rule that is not matching, check the
interface before anything else.

## Aliases

Aliases are named sets substituted into rules at ruleset generation time.

| Type | Contents | Notes |
|---|---|---|
| Host | IPs and FQDNs | FQDNs are resolved periodically; a rule's meaning can change without an edit |
| Network | CIDRs, ranges | Ranges are expanded into the smallest set of CIDRs |
| Port | Ports and ranges | Usable only in port fields |
| URL / URL Table | Fetched lists | URL Table keeps the list in a `pf` table and is the right choice for large feeds |
| Nested | Other aliases | Aliases can contain aliases |

Operational notes:

- A hostname alias that fails to resolve keeps its last known value. A rule can
  therefore be enforcing stale addresses with no visible error.
- Large host aliases become `pf` tables; inspect the live contents with
  `pfctl -t <alias_name> -T show`, which is the only way to see what a rule is
  *actually* matching right now.
- Aliases are the correct unit of documentation. A ruleset built from
  well-named aliases is auditable; one built from bare CIDRs is not.

## Floating rules

Floating rules apply across interfaces and can match a chosen direction
(`in`, `out`, `any`). Use them for:

- Rules that must apply to many interfaces identically (egress filtering).
- **Outbound** matching, which per-interface tabs cannot express.
- Assigning limiters or queues to traffic without duplicating rules.

Two gotchas:

- Without `quick`, a floating rule marks the packet and evaluation continues, so
  a floating *block* without `quick` may be overridden by a later interface pass.
  Blocking floating rules almost always need `quick`.
- Floating rules are invisible from the interface tabs. When a rule set "makes no
  sense", check the floating tab before assuming a bug. A config with zero
  floating rules (common) is simpler to reason about — note that fact in reviews.

## NAT

### Port forwards (Firewall → NAT → Port Forward)

Rewrite the destination of inbound traffic. Each has an associated filter rule,
which can be:

- auto-created and linked (`<associated-rule-id>`) — edits to the forward update
  the rule;
- `pass` — the forward creates its own implicit pass, bypassing the interface
  rules entirely (convenient, and easy to forget when auditing exposure);
- unassociated — you maintain the filter rule by hand, and drift is possible.

When auditing edge exposure, enumerate forwards *and* their rule mode. A forward
with an unassociated rule that was later disabled is a dead entry; one with
`pass` is live even if the interface tab looks restrictive.

### Outbound NAT modes

| Mode | Behaviour |
|---|---|
| Automatic | pfSense generates rules for all local networks |
| Hybrid | Your rules are evaluated first, then the automatic ones |
| Manual (`advanced`) | **Only** your rules. Anything not covered is not NATed |
| Disabled | No outbound NAT at all (routed/transit designs) |

Manual is required for source-NAT control (static port for SIP/IPsec, per-VLAN
public addresses, NAT to a CARP VIP). It is also the classic outage: add a VLAN,
forget its outbound rule, and that VLAN silently loses internet while everything
else works.

**In an HA pair, outbound NAT must translate to the CARP VIP**, not the node's
own interface address. Otherwise return traffic after a failover arrives at the
wrong node and existing sessions break.

### 1:1 NAT

Maps an entire external address to an internal one, both directions. Filter rules
still apply and are written against the **internal** address. 1:1 NAT takes
precedence over port forwards for the addresses it covers.

### NPt (IPv6)

Prefix translation for IPv6. Used to keep stable internal ULA addressing behind
changing provider prefixes. It is a 1:1 prefix mapping, not stateful NAT, and it
does not provide the "hiding" people expect from IPv4 NAT — firewall rules do
all the work.

### NAT reflection

Lets internal hosts reach a service by its public address. Modes: *Pure NAT*
(preferred, handled in `pf`) and *NAT + Proxy* (a userland helper, limited to
TCP, does not scale). Split-horizon DNS is a better answer than either whenever
you control the resolver — say so when the topic comes up.

## Order of NAT vs filtering

For inbound traffic:

1. Inbound NAT (port forward / 1:1) rewrites the **destination**.
2. Filter rules are evaluated **after** translation.

So the filter rule for a port forward must reference the **internal** IP and the
**internal** port. This is the second-most-common source of confusion after the
direction trap.

For outbound traffic, filtering happens first, then outbound NAT rewrites the
source. That is why a blocked outbound connection never shows up in NAT state.

## States

- Rule changes do **not** affect existing connections. A newly added block takes
  effect for new sessions only; you must reset states
  (Diagnostics → States → Reset States) to enforce it immediately — which drops
  *every* connection through the firewall, including your own session.
- Default state type is `keep state`. `sloppy state` relaxes TCP sequence
  checking and is the standard workaround for asymmetric routing; `none` disables
  state entirely and requires rules in both directions.
- State table limits live in System → Advanced → Firewall & NAT. On a busy box,
  check `pfctl -s info | grep -A2 "State Table"` before blaming rules for
  intermittent failures.
- `pfctl -s state | grep <ip>` shows what is actually established, which settles
  most "is it really connecting?" arguments.

## Policy routing inside rules

Setting `<gateway>` on a pass rule forces matching traffic out a specific gateway
or gateway group, bypassing the routing table. Essentials:

- Policy-routed rules must be **above** any general pass rule, or the general
  rule wins and traffic follows the default route.
- Traffic destined for **directly connected or statically routed networks**
  should be excepted *before* the policy-routing rule, otherwise VPN and inter-VLAN
  traffic gets pushed out the WAN. The idiomatic fix is a pass rule to a
  "local networks" alias with no gateway set, placed first.
- Policy routing interacts badly with asymmetric paths; combine with
  `sloppy state` when both directions cannot be guaranteed.

See `routing-multiwan-frr.md` for gateway groups themselves.

## Limiters and shaping

pfSense has two distinct mechanisms:

- **Limiters** (`<dnshaper>`) — dummynet pipes and queues, applied per rule via
  In/Out pipe fields. This is how per-user or per-VLAN bandwidth caps are built.
  Note the direction semantics: on an inbound rule, the "In" pipe limits traffic
  *entering* that interface. Getting In/Out backwards is the usual reason a limit
  appears to apply to the wrong direction.
- **ALTQ queues** (`<shaper>`) — classic traffic shaping, configured through the
  wizard, restricted to NIC drivers that support ALTQ.

This split matters for migration: OPNsense dropped ALTQ entirely and does all
shaping with dummynet pipes/queues, so limiters port over conceptually while ALTQ
queues must be redesigned.

## Reading the generated ruleset

From the shell:

```sh
pfctl -s rules            # active filter rules, in evaluation order
pfctl -s nat              # active NAT rules
pfctl -s state            # state table
pfctl -s info             # counters, state table usage
pfctl -t <alias> -T show  # live contents of an alias table
pfctl -vvsr              # rules with per-rule packet/byte counters and numbers
```

`pfctl -vvsr` is the highest-value command in a dispute: a rule with zero
evaluations is not being reached, which immediately distinguishes "wrong rule"
from "wrong interface" from "rule above it wins". The generated file is
`/tmp/rules.debug` — diffing it before and after a change shows exactly what the
GUI did.
