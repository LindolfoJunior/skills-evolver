#!/usr/bin/env python3
"""Audit a pfSense config.xml backup and emit a secret-free inventory.

The output is meant to be the first artifact of any audit, documentation or
migration task: it answers "what does this firewall actually do" without
requiring anyone to read twelve thousand lines of XML.

Secrets are never printed. Elements whose names match SECRET_HINTS are reported
as ``<redacted: N bytes>`` so their presence is auditable without exposing the
value. This is deliberately a *denylist plus* an explicit-field allowlist for
each section: the sections below name the fields they print, so a package that
invents a new secret-bearing element cannot leak through a generic dump.

Stdlib only. Usage:

    python pfsense_config_audit.py config.xml
    python pfsense_config_audit.py config.xml --format json --out inventory.json
"""

from __future__ import annotations

import argparse
import json
import os
import re
import ssl
import sys
import tempfile
from collections import Counter, OrderedDict
from datetime import datetime, timezone
from typing import Any
from xml.etree import ElementTree as ET

SECRET_HINTS = re.compile(
    r"(password|passwd|secret|pre-shared|preshared|psk|privatekey|prv|"
    r"shared_key|tls$|tlsauth|authkey|apikey|api_key|token|community|"
    r"bcrypt|md5|crypt|passphrase)",
    re.IGNORECASE,
)


# --------------------------------------------------------------------------
# helpers
# --------------------------------------------------------------------------

def text(node: ET.Element | None, tag: str, default: str = "") -> str:
    """Text of a child element, or default. Never returns None."""
    if node is None:
        return default
    child = node.find(tag)
    if child is None:
        return default
    return (child.text or "").strip() or default


def flag(node: ET.Element | None, tag: str) -> bool:
    """pfSense uses element *presence* for booleans, not its text content."""
    if node is None:
        return False
    child = node.find(tag)
    if child is None:
        return False
    value = (child.text or "").strip().lower()
    return value not in {"0", "false", "no", "off", "disabled"}


def children(node: ET.Element | None, tag: str) -> list[ET.Element]:
    return [] if node is None else list(node.findall(tag))


def endpoint(node: ET.Element | None) -> str:
    """Render a rule <source>/<destination> block compactly."""
    if node is None:
        return "-"
    if node.find("any") is not None:
        base = "any"
    else:
        base = (
            text(node, "network")
            or text(node, "address")
            or "any"
        )
    if node.find("not") is not None:
        base = "!" + base
    port = text(node, "port")
    return f"{base}:{port}" if port else base


def kids(node: ET.Element | None) -> list[ET.Element]:
    """All child elements. Element truthiness is deprecated, so be explicit."""
    return [] if node is None else list(node)


def cert_not_after(stored: str) -> str:
    """Best-effort certificate expiry via the stdlib.

    pfSense stores <crt> as base64 of the *PEM* text, not of the DER bytes, so
    one decode yields a usable PEM. ssl._ssl._test_decode_cert is a private
    helper, so this degrades to "unknown" rather than failing the whole audit.
    """
    tmp = None
    try:
        import base64

        pem = base64.b64decode(stored).decode("ascii", "ignore")
        if "BEGIN CERTIFICATE" not in pem:
            return "unknown"
        fd, tmp = tempfile.mkstemp(suffix=".pem")
        with os.fdopen(fd, "w") as handle:
            handle.write(pem)
        info = ssl._ssl._test_decode_cert(tmp)  # noqa: SLF001
        return info.get("notAfter", "unknown")
    except Exception:  # noqa: BLE001 - expiry is a nicety, not a requirement
        return "unknown"
    finally:
        if tmp and os.path.exists(tmp):
            os.unlink(tmp)


def days_until(not_after: str) -> int | None:
    for fmt in ("%b %d %H:%M:%S %Y %Z", "%b %d %H:%M:%S %Y"):
        try:
            parsed = datetime.strptime(not_after, fmt).replace(tzinfo=timezone.utc)
            return (parsed - datetime.now(timezone.utc)).days
        except ValueError:
            continue
    return None


# --------------------------------------------------------------------------
# section collectors
# --------------------------------------------------------------------------

def collect_system(root: ET.Element) -> dict[str, Any]:
    system = root.find("system")
    revision = root.find("revision")
    stamp = text(revision, "time")
    when = "unknown"
    if stamp.isdigit():
        when = datetime.fromtimestamp(int(stamp), tz=timezone.utc).isoformat()
    return {
        "hostname": f"{text(system, 'hostname')}.{text(system, 'domain')}".strip("."),
        "config_schema_version": text(root, "version"),
        "backup_taken": when,
        "last_change_by": text(revision, "username"),
        "last_change": text(revision, "description"),
        "users": len(children(system, "user")),
        "groups": len(children(system, "group")),
        "timezone": text(system, "timezone"),
        "dns_servers": [
            (node.text or "").strip()
            for node in children(system, "dnsserver")
            if (node.text or "").strip()
        ],
    }


def collect_interfaces(root: ET.Element) -> list[dict[str, Any]]:
    result = []
    for node in kids(root.find("interfaces")):
        result.append(
            {
                "assignment": node.tag,
                "description": text(node, "descr"),
                "device": text(node, "if"),
                "ipv4": (
                    f"{text(node, 'ipaddr')}/{text(node, 'subnet')}"
                    if text(node, "ipaddr")
                    else ""
                ),
                "ipv6": (
                    f"{text(node, 'ipaddrv6')}/{text(node, 'subnetv6')}"
                    if text(node, "ipaddrv6")
                    else ""
                ),
                "enabled": flag(node, "enable"),
                "gateway": text(node, "gateway"),
            }
        )
    return result


def collect_vlans(root: ET.Element) -> list[dict[str, str]]:
    return [
        {
            "device": text(node, "vlanif"),
            "parent": text(node, "if"),
            "tag": text(node, "tag"),
            "description": text(node, "descr"),
        }
        for node in children(root.find("vlans"), "vlan")
    ]


def collect_laggs(root: ET.Element) -> list[dict[str, str]]:
    return [
        {
            "device": text(node, "laggif"),
            "members": text(node, "members"),
            "protocol": text(node, "proto"),
            "description": text(node, "descr"),
        }
        for node in children(root.find("laggs"), "lagg")
    ]


def collect_vips(root: ET.Element) -> list[dict[str, str]]:
    return [
        {
            "mode": text(node, "mode"),
            "interface": text(node, "interface"),
            "address": f"{text(node, 'subnet')}/{text(node, 'subnet_bits')}",
            "vhid": text(node, "vhid"),
            "advskew": text(node, "advskew"),
            "advbase": text(node, "advbase"),
            "description": text(node, "descr"),
            "uniqid": text(node, "uniqid"),
        }
        for node in children(root.find("virtualip"), "vip")
    ]


def collect_gateways(root: ET.Element) -> dict[str, Any]:
    section = root.find("gateways")
    items = [
        {
            "name": text(node, "name"),
            "interface": text(node, "interface"),
            "gateway": text(node, "gateway"),
            "protocol": text(node, "ipprotocol"),
            "weight": text(node, "weight"),
            "monitor": text(node, "monitor"),
            "disabled": flag(node, "disabled"),
            "description": text(node, "descr"),
        }
        for node in children(section, "gateway_item")
    ]
    groups = []
    for node in children(section, "gateway_group"):
        members = []
        for item in children(node, "item"):
            parts = (item.text or "").split("|")
            members.append(
                {
                    "gateway": parts[0] if parts else "",
                    "tier": parts[1] if len(parts) > 1 else "",
                    "monitor_vip": parts[2] if len(parts) > 2 else "",
                }
            )
        groups.append(
            {
                "name": text(node, "name"),
                "trigger": text(node, "trigger"),
                "description": text(node, "descr"),
                "members": members,
            }
        )
    return {
        "gateways": items,
        "groups": groups,
        "default_v4": text(section, "defaultgw4"),
        "default_v6": text(section, "defaultgw6"),
    }


def collect_aliases(root: ET.Element) -> dict[str, Any]:
    by_type: Counter[str] = Counter()
    entries = []
    for node in children(root.find("aliases"), "alias"):
        kind = text(node, "type")
        by_type[kind] += 1
        raw = text(node, "address")
        entries.append(
            {
                "name": text(node, "name"),
                "type": kind,
                "members": len(raw.split()) if raw else 0,
                "description": text(node, "descr"),
                "has_hostnames": bool(re.search(r"[a-zA-Z]", raw.replace(":", ""))),
            }
        )
    return {"by_type": dict(by_type), "entries": entries}


def collect_rules(root: ET.Element) -> dict[str, Any]:
    rules = children(root.find("filter"), "rule")
    per_interface: Counter[str] = Counter()
    detail = []
    disabled = floating = logged = policy_routed = 0
    for index, node in enumerate(rules):
        iface = text(node, "interface", "(none)")
        per_interface[iface] += 1
        is_disabled = node.find("disabled") is not None
        is_floating = node.find("floating") is not None
        gateway = text(node, "gateway")
        disabled += is_disabled
        floating += is_floating
        logged += node.find("log") is not None
        policy_routed += bool(gateway)
        detail.append(
            {
                "order": index,
                "interface": iface,
                "action": text(node, "type"),
                "ipprotocol": text(node, "ipprotocol"),
                "protocol": text(node, "protocol", "any"),
                "source": endpoint(node.find("source")),
                "destination": endpoint(node.find("destination")),
                "gateway": gateway,
                "quick": node.find("quick") is not None,
                "floating": is_floating,
                "disabled": is_disabled,
                "description": text(node, "descr"),
            }
        )
    return {
        "total": len(rules),
        "per_interface": dict(per_interface.most_common()),
        "disabled": disabled,
        "floating": floating,
        "logged": logged,
        "policy_routed": policy_routed,
        "rules": detail,
    }


def collect_nat(root: ET.Element) -> dict[str, Any]:
    section = root.find("nat")
    outbound = section.find("outbound") if section is not None else None
    forwards = [
        {
            "interface": text(node, "interface"),
            "protocol": text(node, "protocol"),
            "source": endpoint(node.find("source")),
            "destination": endpoint(node.find("destination")),
            "target": text(node, "target"),
            "local_port": text(node, "local-port"),
            "rule_mode": (
                "pass"
                if text(node, "associated-rule-id") == "pass"
                else (
                    "linked"
                    if text(node, "associated-rule-id")
                    else "unassociated"
                )
            ),
            "disabled": node.find("disabled") is not None,
            "description": text(node, "descr"),
        }
        for node in children(section, "rule")
    ]
    return {
        "outbound_mode": text(outbound, "mode"),
        "outbound_rules": len(children(outbound, "rule")),
        "port_forwards": forwards,
        "port_forward_count": len(forwards),
        "one_to_one": len(children(section, "onetoone")),
        "npt": len(children(section, "npt")),
    }


def collect_vpn(root: ET.Element) -> dict[str, Any]:
    ipsec = root.find("ipsec")
    openvpn = root.find("openvpn")
    p1 = [
        {
            "description": text(node, "descr"),
            "interface": text(node, "interface"),
            "remote_gateway": text(node, "remote-gateway"),
            "ike": text(node, "iketype"),
            "auth": text(node, "authentication_method"),
            "disabled": node.find("disabled") is not None,
        }
        for node in children(ipsec, "phase1")
    ]
    servers = [
        {
            "vpnid": text(node, "vpnid"),
            "device": f"ovpns{text(node, 'vpnid')}",
            "mode": text(node, "mode"),
            "protocol": text(node, "protocol"),
            "port": text(node, "local_port"),
            "tunnel_network": text(node, "tunnel_network"),
            "interface": text(node, "interface"),
            "disabled": node.find("disable") is not None,
            "description": text(node, "description"),
        }
        for node in children(openvpn, "openvpn-server")
    ]
    clients = [
        {
            "vpnid": text(node, "vpnid"),
            "device": f"ovpnc{text(node, 'vpnid')}",
            "mode": text(node, "mode"),
            "server": text(node, "server_addr"),
            "port": text(node, "server_port"),
            "description": text(node, "description"),
        }
        for node in children(openvpn, "openvpn-client")
    ]
    return {
        "ipsec_phase1": p1,
        "ipsec_phase2_count": len(children(ipsec, "phase2")),
        "openvpn_servers": servers,
        "openvpn_clients": clients,
        "openvpn_csc": len(children(openvpn, "openvpn-csc")),
    }


def collect_pki(root: ET.Element, check_expiry: bool) -> dict[str, Any]:
    cas = []
    for node in root.findall("ca"):
        entry = {"name": text(node, "descr"), "refid": text(node, "refid")}
        if check_expiry:
            entry["expires"] = cert_not_after(text(node, "crt"))
            entry["days_left"] = days_until(entry["expires"])
        cas.append(entry)
    certs = []
    for node in root.findall("cert"):
        entry = {
            "name": text(node, "descr"),
            "refid": text(node, "refid"),
            "ca": text(node, "caref"),
            "has_private_key": node.find("prv") is not None,
        }
        if check_expiry:
            entry["expires"] = cert_not_after(text(node, "crt"))
            entry["days_left"] = days_until(entry["expires"])
        certs.append(entry)
    return {
        "cas": cas,
        "certs": certs,
        "crls": len(root.findall("crl")),
    }


def collect_dns_dhcp(root: ET.Element) -> dict[str, Any]:
    unbound = root.find("unbound")
    dnsmasq = root.find("dnsmasq")
    dhcpd = root.find("dhcpd")
    scopes = []
    for node in kids(dhcpd):
        rng = node.find("range")
        if rng is None:
            continue
        scopes.append(
            {
                "interface": node.tag,
                "range": f"{text(rng, 'from')} - {text(rng, 'to')}",
                "gateway": text(node, "gateway"),
                "dns": [
                    (child.text or "").strip()
                    for child in children(node, "dnsserver")
                ],
                "static_mappings": len(children(node, "staticmap")),
                "failover_peer": text(node, "failover_peerip"),
            }
        )
    return {
        "unbound_enabled": flag(unbound, "enable"),
        "unbound_forwarding": flag(unbound, "forwarding"),
        "unbound_dnssec": flag(unbound, "dnssec"),
        "unbound_host_overrides": len(children(unbound, "hosts")),
        "unbound_domain_overrides": len(children(unbound, "domainoverrides")),
        "unbound_active_interfaces": text(unbound, "active_interface"),
        "dnsmasq_enabled": flag(dnsmasq, "enable"),
        "dhcp_scopes": scopes,
        "dhcpv6_scopes": len(
            [n for n in kids(root.find("dhcpdv6")) if n.find("range") is not None]
        ),
        "dhcp_relay": flag(root.find("dhcrelay"), "enable"),
    }


def collect_ha(root: ET.Element) -> dict[str, Any]:
    hasync = root.find("hasync")
    if hasync is None:
        return {"configured": False}
    synced = []
    settings = {}
    for node in list(hasync):
        if SECRET_HINTS.search(node.tag):
            settings[node.tag] = f"<redacted: {len(node.text or '')} bytes>"
            continue
        value = (node.text or "").strip()
        settings[node.tag] = value
        if node.tag.startswith("synchronize") and value:
            synced.append(node.tag.replace("synchronize", ""))
    return {
        "configured": True,
        "pfsync_enabled": settings.get("pfsyncenabled", "") == "on",
        "pfsync_interface": settings.get("pfsyncinterface", ""),
        "pfsync_peer": settings.get("pfsyncpeerip", ""),
        "config_sync_target": settings.get("synchronizetoip", ""),
        "sync_user": settings.get("username", ""),
        "synced_sections": sorted(synced),
    }


# Registry bookkeeping elements, not package configuration. They appear in every
# config and say nothing about what the firewall does.
PACKAGE_NOISE = {"menu", "package", "service", "tab", "include_file"}


def collect_packages(root: ET.Element) -> dict[str, Any]:
    section = root.find("installedpackages")
    names = sorted(
        {node.tag for node in kids(section) if node.tag not in PACKAGE_NOISE}
    )
    return {"config_trees": names, "count": len(names)}


def collect_shaping(root: ET.Element) -> dict[str, int]:
    return {
        "altq_queues": len(kids(root.find("shaper"))),
        "limiters": len(kids(root.find("dnshaper"))),
        "static_routes": len(children(root.find("staticroutes"), "route")),
    }


# --------------------------------------------------------------------------
# migration flags
# --------------------------------------------------------------------------

MIGRATION_CHECKS = [
    (
        "snort",
        "Snort has no OPNsense equivalent — rebuild on Suricata (rule categories "
        "and blocking model differ).",
    ),
    (
        "zeek",
        "Zeek has no OPNsense plugin — plan a separate sensor host or accept the "
        "capability loss.",
    ),
    (
        "pfblockerng",
        "pfBlockerNG has no direct equivalent — reassemble from Unbound "
        "blocklists plus URLTable/GeoIP aliases. Hand-maintained exceptions are "
        "the hard part.",
    ),
    (
        "frr",
        "FRR exists on OPNsense (os-frr) but the configuration model differs — "
        "BGP/OSPF must be re-entered and re-filtered by hand.",
    ),
    (
        "haproxy",
        "HAProxy exists on OPNsense (os-haproxy) with a different UI — export "
        "the generated haproxy.conf as the migration input.",
    ),
    (
        "shellcmd",
        "Shellcmd entries hide undocumented boot-time workarounds — read them; "
        "on OPNsense reproduce via /usr/local/etc/rc.syshook.d/.",
    ),
]


def migration_flags(data: dict[str, Any]) -> list[str]:
    flags: list[str] = []
    packages = " ".join(data["packages"]["config_trees"]).lower()
    for needle, message in MIGRATION_CHECKS:
        if needle in packages:
            flags.append(message)

    if data["shaping"]["altq_queues"]:
        flags.append(
            "ALTQ traffic-shaper queues are present. OPNsense dropped ALTQ "
            "entirely — these must be redesigned as dummynet pipes/queues."
        )
    if data["shaping"]["limiters"]:
        flags.append(
            f"{data['shaping']['limiters']} limiter object(s) — these map "
            "conceptually onto OPNsense pipes/queues but must be re-created."
        )
    if data["nat"]["outbound_mode"] == "advanced":
        flags.append(
            "Outbound NAT is Manual. Every source network needs an explicit rule "
            "on the target platform; a missing one silently kills that segment's "
            "internet."
        )
    if data["nat"]["npt"]:
        flags.append(
            f"{data['nat']['npt']} NPTv6 mapping(s) — confirm IPv6 prefix "
            "translation is reproduced before cutover."
        )
    if data["ha"].get("configured"):
        flags.append(
            "HA is configured. CARP VIPs, pfsync and config sync must be rebuilt "
            "on the target; VIP internal IDs (_vip<hash>) will differ, so every "
            "service bound to a VIP needs re-binding."
        )
    if data["vpn"]["ipsec_phase1"] and not data["vpn"]["ipsec_phase2_count"]:
        flags.append(
            "IPsec phase 1 exists with no phase 2 entries — the tunnel cannot "
            "carry traffic as configured. Confirm whether it is dead weight "
            "before spending migration effort on it."
        )
    vip_refs = [
        item
        for item in data["vpn"]["ipsec_phase1"]
        if item["interface"].startswith("_vip")
    ]
    if vip_refs:
        flags.append(
            f"{len(vip_refs)} IPsec phase 1 entry/entries bound to a CARP VIP by "
            "internal ID — these bindings do not survive a rebuild."
        )
    ovpn = len(data["vpn"]["openvpn_servers"])
    if ovpn > 2:
        flags.append(
            f"{ovpn} OpenVPN server instances, each an assigned interface with "
            "its own rules and PKI. Budget migration effort per instance, not in "
            "aggregate."
        )
    if data["dns_dhcp"]["dhcp_scopes"]:
        flags.append(
            "DHCP scopes present — ISC dhcpd is end-of-life and OPNsense 26.1 "
            "deprecated it. Target Kea or Dnsmasq and re-enter static mappings."
        )
    expiring = [
        cert
        for cert in data["pki"]["certs"]
        if isinstance(cert.get("days_left"), int) and cert["days_left"] < 90
    ]
    if expiring:
        flags.append(
            f"{len(expiring)} certificate(s) expire within 90 days — renew before "
            "migrating, not during."
        )
    return flags


# --------------------------------------------------------------------------
# rendering
# --------------------------------------------------------------------------

def build(path: str, check_expiry: bool) -> dict[str, Any]:
    tree = ET.parse(path)
    root = tree.getroot()
    if root.tag != "pfsense":
        raise SystemExit(
            f"Root element is <{root.tag}>, expected <pfsense>. "
            "An <opnsense> file needs the OPNsense tooling instead."
        )
    data: dict[str, Any] = OrderedDict()
    data["system"] = collect_system(root)
    data["interfaces"] = collect_interfaces(root)
    data["vlans"] = collect_vlans(root)
    data["laggs"] = collect_laggs(root)
    data["virtual_ips"] = collect_vips(root)
    data["routing"] = collect_gateways(root)
    data["aliases"] = collect_aliases(root)
    data["rules"] = collect_rules(root)
    data["nat"] = collect_nat(root)
    data["vpn"] = collect_vpn(root)
    data["pki"] = collect_pki(root, check_expiry)
    data["dns_dhcp"] = collect_dns_dhcp(root)
    data["ha"] = collect_ha(root)
    data["shaping"] = collect_shaping(root)
    data["packages"] = collect_packages(root)
    data["migration_flags"] = migration_flags(data)
    return data


def table(rows: list[list[str]], header: list[str]) -> str:
    out = ["| " + " | ".join(header) + " |"]
    out.append("|" + "|".join("---" for _ in header) + "|")
    for row in rows:
        out.append("| " + " | ".join(str(cell).replace("|", "\\|") for cell in row) + " |")
    return "\n".join(out)


def render_markdown(data: dict[str, Any]) -> str:
    sysinfo = data["system"]
    iface_by_name = {
        item["assignment"]: item["description"] or item["assignment"]
        for item in data["interfaces"]
    }
    out: list[str] = []
    add = out.append

    add(f"# pfSense inventory — {sysinfo['hostname']}")
    add("")
    add(
        f"Backup taken {sysinfo['backup_taken']} · config schema "
        f"`{sysinfo['config_schema_version']}` (schema, not product version) · "
        f"{sysinfo['users']} users"
    )
    add("")
    add(f"Last change: {sysinfo['last_change']}")
    add("")

    if data["migration_flags"]:
        add("## Migration flags")
        add("")
        for item in data["migration_flags"]:
            add(f"- {item}")
        add("")

    add("## Interfaces")
    add("")
    add(
        table(
            [
                [
                    item["assignment"],
                    item["description"],
                    item["device"],
                    item["ipv4"] or "-",
                    item["ipv6"] or "-",
                    "yes" if item["enabled"] else "**no**",
                ]
                for item in data["interfaces"]
            ],
            ["assign", "description", "device", "ipv4", "ipv6", "enabled"],
        )
    )
    add("")

    if data["laggs"]:
        add("## LAGG")
        add("")
        add(
            table(
                [
                    [i["device"], i["members"], i["protocol"], i["description"]]
                    for i in data["laggs"]
                ],
                ["device", "members", "protocol", "description"],
            )
        )
        add("")

    if data["vlans"]:
        add("## VLANs")
        add("")
        add(
            table(
                [
                    [i["device"], i["parent"], i["tag"], i["description"]]
                    for i in data["vlans"]
                ],
                ["device", "parent", "tag", "description"],
            )
        )
        add("")

    if data["virtual_ips"]:
        modes = Counter(i["mode"] for i in data["virtual_ips"])
        add("## Virtual IPs")
        add("")
        add(f"{len(data['virtual_ips'])} total — " + ", ".join(
            f"{count} {mode}" for mode, count in modes.items()
        ))
        add("")
        add(
            table(
                [
                    [
                        i["mode"],
                        iface_by_name.get(i["interface"], i["interface"]),
                        i["address"],
                        i["vhid"],
                        i["advskew"],
                        i["description"],
                    ]
                    for i in data["virtual_ips"]
                ],
                ["mode", "interface", "address", "vhid", "skew", "description"],
            )
        )
        add("")

    routing = data["routing"]
    add("## Routing")
    add("")
    add(
        f"Default IPv4 gateway: `{routing['default_v4'] or '(auto)'}` · "
        f"IPv6: `{routing['default_v6'] or '(auto)'}` · "
        f"{data['shaping']['static_routes']} static route(s)"
    )
    add("")
    if routing["gateways"]:
        add(
            table(
                [
                    [
                        i["name"],
                        iface_by_name.get(i["interface"], i["interface"]),
                        i["gateway"],
                        i["protocol"],
                        i["weight"],
                        i["monitor"] or "(gateway)",
                    ]
                    for i in routing["gateways"]
                ],
                ["gateway", "interface", "next hop", "proto", "weight", "monitor"],
            )
        )
        add("")
    for group in routing["groups"]:
        members = ", ".join(
            f"{m['gateway']} (tier {m['tier']})" for m in group["members"]
        )
        add(
            f"- **{group['name']}** — trigger `{group['trigger']}` — {members}"
        )
    if routing["groups"]:
        add("")

    add("## Rules and NAT")
    add("")
    rules = data["rules"]
    nat = data["nat"]
    add(
        f"{rules['total']} filter rules "
        f"({rules['disabled']} disabled, {rules['floating']} floating, "
        f"{rules['policy_routed']} policy-routed, {rules['logged']} logged)"
    )
    add("")
    add(
        table(
            [
                [iface_by_name.get(name, name), name, count]
                for name, count in rules["per_interface"].items()
            ],
            ["interface", "assign", "rules"],
        )
    )
    add("")
    add(
        f"Outbound NAT mode: **{nat['outbound_mode'] or 'automatic'}** "
        f"({nat['outbound_rules']} rules) · {nat['port_forward_count']} port "
        f"forwards · {nat['one_to_one']} 1:1 · {nat['npt']} NPTv6"
    )
    add("")
    aliases = data["aliases"]
    add(
        "Aliases: "
        + ", ".join(f"{count} {kind}" for kind, count in aliases["by_type"].items())
    )
    add("")

    add("## VPN")
    add("")
    vpn = data["vpn"]
    add(
        f"IPsec: {len(vpn['ipsec_phase1'])} phase 1 / "
        f"{vpn['ipsec_phase2_count']} phase 2 · "
        f"OpenVPN: {len(vpn['openvpn_servers'])} servers, "
        f"{len(vpn['openvpn_clients'])} clients, {vpn['openvpn_csc']} overrides"
    )
    add("")
    if vpn["openvpn_servers"]:
        add(
            table(
                [
                    [
                        i["device"],
                        i["mode"],
                        f"{i['protocol']}/{i['port']}",
                        i["tunnel_network"],
                        i["description"],
                    ]
                    for i in vpn["openvpn_servers"]
                ],
                ["device", "mode", "listen", "tunnel net", "description"],
            )
        )
        add("")
    for phase1 in vpn["ipsec_phase1"]:
        add(
            f"- IPsec **{phase1['description']}** — {phase1['ike']} to "
            f"`{phase1['remote_gateway']}` on `{phase1['interface']}`"
        )
    if vpn["ipsec_phase1"]:
        add("")

    pki = data["pki"]
    add("## PKI")
    add("")
    add(f"{len(pki['cas'])} CAs · {len(pki['certs'])} certificates · {pki['crls']} CRLs")
    add("")
    soon = sorted(
        (c for c in pki["certs"] if isinstance(c.get("days_left"), int)),
        key=lambda c: c["days_left"],
    )[:10]
    if soon:
        add("Nearest expiries:")
        add("")
        add(
            table(
                [[c["name"], c["expires"], c["days_left"]] for c in soon],
                ["certificate", "expires", "days left"],
            )
        )
        add("")

    add("## DNS and DHCP")
    add("")
    dns = data["dns_dhcp"]
    add(
        f"Unbound enabled: {dns['unbound_enabled']} "
        f"(forwarding {dns['unbound_forwarding']}, DNSSEC {dns['unbound_dnssec']}, "
        f"{dns['unbound_host_overrides']} host / "
        f"{dns['unbound_domain_overrides']} domain overrides) · "
        f"dnsmasq enabled: {dns['dnsmasq_enabled']}"
    )
    add("")
    if dns["dhcp_scopes"]:
        add(
            table(
                [
                    [
                        iface_by_name.get(i["interface"], i["interface"]),
                        i["range"],
                        i["gateway"] or "(interface)",
                        ", ".join(i["dns"]) or "(interface)",
                        i["static_mappings"],
                        i["failover_peer"] or "-",
                    ]
                    for i in dns["dhcp_scopes"]
                ],
                ["interface", "range", "gateway", "dns", "statics", "failover peer"],
            )
        )
        add("")

    add("## High availability")
    add("")
    ha = data["ha"]
    if not ha.get("configured"):
        add("Not configured.")
    else:
        add(
            f"pfsync {'on' if ha['pfsync_enabled'] else 'off'} via "
            f"`{iface_by_name.get(ha['pfsync_interface'], ha['pfsync_interface'])}` "
            f"to `{ha['pfsync_peer']}` · config sync to `{ha['config_sync_target']}` "
            f"as `{ha['sync_user']}`"
        )
        add("")
        add(
            "Synced sections (edit these on the primary only): "
            + ", ".join(ha["synced_sections"])
        )
    add("")

    add("## Packages")
    add("")
    add(", ".join(f"`{name}`" for name in data["packages"]["config_trees"]))
    add("")
    add(
        f"Shaping: {data['shaping']['altq_queues']} ALTQ queue object(s), "
        f"{data['shaping']['limiters']} limiter object(s)"
    )
    add("")

    return "\n".join(out)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("config", help="path to a pfSense config.xml backup")
    parser.add_argument(
        "--format", choices=("markdown", "json"), default="markdown"
    )
    parser.add_argument("--out", help="write to a file instead of stdout")
    parser.add_argument(
        "--no-expiry",
        action="store_true",
        help="skip certificate expiry parsing (faster on large PKI)",
    )
    args = parser.parse_args()

    data = build(args.config, check_expiry=not args.no_expiry)
    rendered = (
        json.dumps(data, indent=2)
        if args.format == "json"
        else render_markdown(data)
    )

    if args.out:
        with open(args.out, "w", encoding="utf-8") as handle:
            handle.write(rendered)
        print(f"wrote {args.out}", file=sys.stderr)
    else:
        print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
