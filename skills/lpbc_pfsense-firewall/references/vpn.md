# VPN: IPsec, OpenVPN, WireGuard, and certificates

## Certificates and CAs

`<ca>`, `<cert>` and `<crl>` hold PKI material, referenced elsewhere by `refid`.
The System → Cert. Manager UI is the only supported way to create them, but you
can import existing material.

- Certificates are bound by `refid`, not by name. Renaming is safe; recreating is
  not — a new `refid` orphans every reference (VPN server, WebGUI, HAProxy).
- A single CA per purpose is the maintainable pattern. A firewall with a separate
  CA per VPN instance is defensible for tenant isolation but multiplies renewal
  work — note it when documenting, and confirm renewal is tracked.
- Watch for **expiry**: an expired VPN server certificate is a total outage of
  that tunnel, and pfSense does not warn loudly. Any audit should list
  certificates by expiry date.
- CRLs must be attached to the VPN server for revocation to have any effect.
  A revoked user certificate with no CRL bound still works.
- The `acme` package automates Let's Encrypt issuance and can restart services on
  renewal; verify the restart action exists, or renewals succeed while services
  keep serving the old certificate.

## IPsec

`<ipsec>` holds `phase1` (IKE SA) and `phase2` (child SAs) entries.

Phase 1 essentials:

- `<interface>` — the local endpoint. **On an HA pair this must be a CARP VIP**
  (stored as `_vip<hash>`), or the tunnel dies on failover.
- `<remote-gateway>` — a peer address, or `0.0.0.0` for a responder-only tunnel
  accepting connections from any address (mobile clients, or peers with dynamic
  IPs). `0.0.0.0` plus PSK authentication is a weak combination; prefer
  certificates or per-peer identifiers.
- `<iketype>` — `ikev2` unless the peer forces `ikev1`. IKEv2 handles rekeying
  and mobility far better.
- Encryption/hash/DH group must match the peer **exactly**. Mismatch presents as
  phase 1 never completing, with `NO_PROPOSAL_CHOSEN` in the log.
- `<myid_type>` / `<peerid_type>` — the usual cause of "it worked in the lab":
  behind NAT, the peer sees a different address than the one configured, so
  identifiers must be explicit.

Phase 2 essentials:

- Local and remote networks must be **mirrored** on the peer. Asymmetric
  definitions produce a tunnel that comes up and passes nothing.
- Multiple phase 2 entries are cheaper and clearer than one broad selector when
  the peer is a policy-based device.
- `Automatically ping host` keeps otherwise-idle tunnels alive.

Filtering: traffic arriving through IPsec is filtered on the **IPsec** tab
(`enc0`) unless VTI mode is used, in which case it is filtered on the assigned
`ipsecN` interface. Rules on `enc0` are easy to overlook when auditing — check
for them explicitly.

Diagnostics:

```sh
swanctl --list-sas          # active SAs (strongSwan)
ipsec statusall             # legacy view, still present on many versions
```

Status → IPsec shows the same data. When a tunnel is up but traffic fails, the
problem is almost always phase 2 selectors, a missing `enc0` rule, or NAT being
applied to traffic that should enter the tunnel — check outbound NAT for a rule
that catches the tunnel's source network.

## OpenVPN

`<openvpn>` holds `openvpn-server`, `openvpn-client` and client-specific
overrides. Each instance has a `<vpnid>` that determines its device name
(`ovpns1`, `ovpnc2`) and therefore its interface assignment.

Modes:

| Mode | Use |
|---|---|
| `server_tls_user` | Remote access with certificate **and** user authentication |
| `server_tls` | Remote access, certificate only |
| `server_user` | User auth only — weakest, avoid |
| `p2p_tls` | Site-to-site with TLS |
| `p2p_shared_key` | Site-to-site with a static key. Deprecated, no PFS, single tunnel |

Design notes:

- **Topology `subnet`** is correct for modern deployments; `net30` exists for
  ancient clients and wastes addresses.
- `server_tls_user` against LDAP/RADIUS is the common enterprise pattern. Check
  that the authentication server has a **fallback** or that its failure mode is
  understood — an unreachable LDAP means nobody connects.
- **Client-specific overrides** (CSC) push per-user routes and IPs. They are
  matched by certificate common name; a CN typo means the override silently does
  not apply.
- `redirect-gateway` sends all client traffic through the tunnel. Combined with
  Manual outbound NAT it requires an explicit NAT rule for the tunnel subnet.
- Many separate server instances (one per tenant/purpose, each on its own port
  and its own `ovpnsN` interface) is a legitimate isolation pattern. It means
  each tunnel is a separate security zone with its own rules — document them
  individually, and expect the certificate/CA count to be large.
- The **OpenVPN Client Export** package builds ready-to-use client bundles. It
  depends on the server's certificate and on the hostname clients use; both must
  be right before export.

Filtering: rules on the **OpenVPN** tab apply to all unassigned instances. Once
an instance is assigned as an interface and enabled, its own tab takes over.
Having both is a frequent source of confusion — prefer assigned interfaces for
anything non-trivial.

Diagnostics: Status → OpenVPN shows connected clients and routes. The instance
log (Status → System Logs → OpenVPN) names the exact TLS or auth failure; read it
before theorising.

## WireGuard

On pfSense, WireGuard is a package (`pfSense-pkg-WireGuard`), reintroduced after
being pulled from the base system. It is capable but has had a rockier history
here than on OPNsense, where it is integrated.

- Peers are defined by public key and allowed IPs. **Allowed IPs is both the
  routing table and the ACL** for that peer — an overly broad entry on one peer
  swallows traffic meant for another.
- There is no dynamic negotiation: keys and addresses are static, which makes it
  excellent for site-to-site and awkward for large user populations.
- Assign the tunnel as an interface for rules, gateways and policy routing.
- If you plan to migrate to OPNsense, WireGuard is the one VPN technology that is
  materially better supported on the other side — worth considering as the
  migration target for site-to-site tunnels.

## What to verify in any VPN audit

1. Every server instance's certificate expiry date.
2. Whether phase 1 / server instances are bound to a CARP VIP on HA pairs.
3. Whether the tunnel's networks are excluded from policy routing and from
   outbound NAT.
4. Which firewall tab actually filters the tunnel's traffic, and whether rules
   exist there.
5. Authentication backend reachability and failure mode.
6. Deprecated configurations: shared-key OpenVPN, IKEv1, PSK with `0.0.0.0`,
   `server_user` mode, expired-but-still-referenced CAs.
