# VPN: WireGuard, IPsec, OpenVPN, and PKI

## PKI

**System → Trust → Authorities / Certificates / Revocation**. Certificates are
referenced by internal ID, so recreating one orphans everything pointing at it.

- Import existing CAs and certificates as PEM (certificate + private key) when
  migrating; re-issuing means redistributing client configurations.
- **List certificates by expiry** in any audit. An expired VPN server certificate
  is a full outage of that tunnel and the platform does not warn loudly.
- Attach a **CRL** to VPN servers, or revoking a user certificate has no effect.
- `os-acme-client` automates Let's Encrypt. Verify the validation method
  (DNS-01 works for internal names and behind a firewall; HTTP-01 needs inbound
  reachability) and that **restart actions** are attached — renewal without a
  restart action means services keep serving the old certificate.

## WireGuard

Integrated since 24.1 (kernel implementation, GUI under **VPN → WireGuard**).
This is where OPNsense is meaningfully ahead of pfSense, and it is worth
proposing as the target for site-to-site tunnels during a migration.

- An **instance** is the local endpoint (private key, listen port, tunnel
  address); **peers** are the remote ends (public key, allowed IPs, optional
  endpoint and keepalive).
- **Allowed IPs is both the routing table and the ACL** for that peer. An overly
  broad entry on one peer swallows traffic meant for another — this is the single
  most common WireGuard misconfiguration.
- **Assign the instance as an interface** for firewall rules, gateways and policy
  routing. Without assignment you get a tunnel you cannot properly control.
- Set a **persistent keepalive** on the side behind NAT, or the tunnel only works
  in one direction until traffic flows.
- There is no negotiation and no user database: keys and addresses are static.
  Excellent for site-to-site, awkward for large user populations — for those,
  OpenVPN with an authentication backend remains the better fit.

## IPsec

**VPN → IPsec**. Two models coexist: the legacy tunnel settings and the newer
**Connections** model (`swanctl`-based). Which one a box uses depends on version
and history; check before giving instructions, and do not mix them for the same
tunnel.

- **Local endpoint on an HA pair must be a CARP VIP**, or the tunnel dies on
  failover.
- **IKEv2** unless the peer forces IKEv1.
- Proposals must match the peer exactly; a mismatch shows as phase 1 never
  completing with `NO_PROPOSAL_CHOSEN` in the log.
- Identifiers matter behind NAT: the peer sees a different address than the one
  configured, so local/remote IDs usually need to be explicit.
- Phase 2 selectors must mirror the peer's. Asymmetric definitions give you a
  tunnel that comes up and passes nothing.
- **A phase 1 with no phase 2 carries no traffic.** If an inventory shows that,
  the tunnel is dead weight — confirm before spending effort migrating it.
- Filtering: policy-based IPsec traffic is filtered on the **IPsec** interface
  group (`enc0`); VTI mode uses the assigned interface. Rules on `enc0` are easy
  to overlook because no visible interface carries them.

```sh
swanctl --list-sas
swanctl --list-conns
```

When a tunnel is up but traffic fails, check in this order: phase 2 selectors,
`enc0` rules, and whether outbound NAT is catching traffic that should enter the
tunnel.

## OpenVPN

**VPN → OpenVPN**. Like IPsec, there are two models: the legacy servers/clients
pages and the newer **Instances** page. The legacy model is what a pfSense
migration maps onto most directly; Instances is where development is going.

Modes: `server_tls_user` (certificate + user auth), `server_tls`,
`p2p_tls` (site-to-site), and shared-key p2p (deprecated — no PFS, single
tunnel, avoid).

- Use topology **subnet**; `net30` exists only for very old clients.
- Each instance gets a `vpnid` determining its `ovpnsN` device. **Recreate
  instances in the same order** during a migration, or interface assignments
  shift and rules attach to the wrong tunnel.
- **Client-specific overrides** push per-user routes and addresses, matched by
  certificate common name. A CN typo means the override silently does not apply.
- `redirect-gateway` sends all client traffic through the tunnel; with Manual
  outbound NAT it needs an explicit NAT rule for the tunnel subnet.
- **Client export** is built in (`os-openvpn-client-export` style functionality
  under the OpenVPN menu) and depends on the server certificate and the hostname
  clients use — both must be right before exporting.
- Authentication backends live under **System → Access → Servers** (LDAP,
  RADIUS). Check the failure mode: an unreachable backend means nobody connects.

Many separate instances — one per tenant, each on its own port and its own
assigned interface — is a legitimate isolation pattern. It means each tunnel is
its own security zone with its own rules and PKI, so budget migration and review
effort **per instance**, not in aggregate.

## What to verify in any VPN audit

1. Certificate expiry for every server instance and CA.
2. Whether endpoints are bound to a CARP VIP on HA pairs.
3. Whether tunnel networks are excluded from policy routing and outbound NAT.
4. Which interface or group actually filters the tunnel's traffic, and whether
   rules exist there.
5. Authentication backend reachability and failure behaviour.
6. Deprecated configurations: shared-key OpenVPN, IKEv1, PSK with a wildcard
   peer, phase 1 entries with no phase 2.
