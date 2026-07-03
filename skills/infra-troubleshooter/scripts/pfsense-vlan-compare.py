#!/usr/bin/env python3
"""
pfsense-vlan-compare.py — Audita uma interface/VLAN em um backup de pfSense/OPNsense.

Por padrao analisa UM unico config.xml. Opcionalmente:
  --carp CONFIG2.xml  : compara o no principal com o secundario de um par CARP
                        (so use se o ambiente tiver CARP e o usuario fornecer o 2o XML)
  --ref VLAN          : compara a VLAN alvo com uma VLAN-irma que funciona, para
                        revelar as convencoes do ambiente (acelerador opcional)

Ver references/firewall-config-analysis.md e references/firewall-ha-carp.md.

Uso:
    python3 pfsense-vlan-compare.py CONFIG.xml --vlan 104
    python3 pfsense-vlan-compare.py CONFIG.xml --vlan 104 --ref 106
    python3 pfsense-vlan-compare.py PRINCIPAL.xml --vlan 104 --carp SECUNDARIO.xml --ref 106

A busca por --vlan/--ref casa pela tag de VLAN, pelo nome (descr) ou pelo
sufixo do 'if' (ex: lagg0.104). Funciona com config.xml de pfSense e OPNsense.
"""

import argparse
import sys
import xml.etree.ElementTree as ET


def load(path):
    try:
        return ET.parse(path).getroot()
    except Exception as e:
        sys.exit(f"Erro ao ler {path}: {e}")


def find_interface(root, needle):
    needle = str(needle).lower()
    ifaces = root.find("interfaces")
    if ifaces is None:
        return None, None
    for node in list(ifaces):
        descr = (node.findtext("descr") or "").lower()
        ifname = (node.findtext("if") or "").lower()
        if needle in descr or ifname.endswith("." + needle) or needle == ifname:
            return node.tag, node
    return None, None


def iface_summary(node):
    if node is None:
        return None
    return {
        "enable": node.find("enable") is not None,
        "descr": node.findtext("descr") or "",
        "if": node.findtext("if") or "",
        "ipaddr": node.findtext("ipaddr") or "",
        "subnet": node.findtext("subnet") or "",
        "ipaddrv6": node.findtext("ipaddrv6") or "",
        "subnetv6": node.findtext("subnetv6") or "",
    }


def carp_vips(root, iface_tag):
    out = []
    vips = root.find("virtualip")
    if vips is None:
        return out
    for vip in vips.findall("vip"):
        if (vip.findtext("mode") or "") != "carp":
            continue
        if (vip.findtext("interface") or "") != iface_tag:
            continue
        out.append({
            "descr": vip.findtext("descr") or "",
            "subnet": vip.findtext("subnet") or "",
            "vhid": vip.findtext("vhid") or "",
            "advskew": vip.findtext("advskew") or "",
            "advbase": vip.findtext("advbase") or "",
        })
    return out


def count_filter_rules(root, iface_tag):
    f = root.find("filter")
    if f is None:
        return 0
    return sum(1 for r in f.findall("rule") if (r.findtext("interface") or "") == iface_tag)


def count_nat_portfwd(root, needle):
    nat = root.find("nat")
    if nat is None:
        return 0
    n = 0
    needle = str(needle).lower()
    for r in nat.findall("rule"):
        if needle in ET.tostring(r, encoding="unicode").lower():
            n += 1
    return n


def openvpn_local_networks(root, needle):
    ov = root.find("openvpn")
    if ov is None:
        return []
    out = []
    needle = str(needle).lower()
    for srv in ov.findall("openvpn-server"):
        desc = (srv.findtext("description") or "").lower()
        ln = srv.findtext("local_network") or ""
        co = srv.findtext("custom_options") or ""
        if needle in desc or needle in ln.lower() or needle in co.lower():
            out.append({
                "description": srv.findtext("description") or "",
                "local_network": ln,
                "custom_options": co[:200],
                "cert_depth": srv.findtext("cert_depth") or "",
                "protocol": srv.findtext("protocol") or "",
                "local_port": srv.findtext("local_port") or "",
                "dev_mode": srv.findtext("dev_mode") or "",
                "tunnel_network": srv.findtext("tunnel_network") or "",
                "tls_type": srv.findtext("tls_type") or "",
            })
    return out


def report(label, root, needle):
    tag, node = find_interface(root, needle)
    s = iface_summary(node)
    print(f"\n=== {label} :: VLAN/iface '{needle}' (bloco {tag}) ===")
    if s is None:
        print("  !! Interface NAO encontrada")
        return tag, s
    print(f"  descr        : {s['descr']}")
    print(f"  if           : {s['if']}")
    print(f"  enable       : {'SIM' if s['enable'] else '>>> NAO (interface desabilitada) <<<'}")
    print(f"  ipv4         : {s['ipaddr']}/{s['subnet']}")
    print(f"  ipv6         : {s['ipaddrv6']}/{s['subnetv6']}")
    vips = carp_vips(root, tag)
    if vips:
        for v in vips:
            print(f"  CARP VIP     : {v['subnet']} vhid={v['vhid']} advskew={v['advskew']} advbase={v['advbase']} ({v['descr']})")
    print(f"  regras fw    : {count_filter_rules(root, tag)}")
    print(f"  regras NAT*  : {count_nat_portfwd(root, needle)}  (*match por texto, confira manualmente)")
    for o in openvpn_local_networks(root, needle):
        print(f"  OpenVPN      : '{o['description']}' proto={o['protocol']}/{o['dev_mode']} port={o['local_port']}")
        print(f"                 tunnel_network={o['tunnel_network']} local_network='{o['local_network']}' tls_type={o['tls_type']}")
        cd = o["cert_depth"]
        note = ""
        if cd in ("", "1"):
            note = "  <<< confira: se a CA tem intermediarias, cert_depth baixo rejeita o cliente no TLS"
        print(f"                 cert_depth={cd or '(vazio)'}{note}")
    return tag, s


def single_checks(s):
    print("\n--- Checagem (config unico) ---")
    if s is None:
        return
    if not s["enable"]:
        print("  !! Interface DESABILITADA (deny-all + VIP nao sobe)")
    if not s["ipaddr"]:
        print("  !! Sem IPv4 configurado na interface")


def carp_checks(s1, s2):
    print("\n--- Checagem HA/CARP (principal x secundario) ---")
    if not (s1 and s2):
        print("  (uma das interfaces nao foi encontrada; checagem de par ignorada)")
        return
    if s1["ipaddr"] and s1["ipaddr"] == s2["ipaddr"]:
        print(f"  !! IPv4 fisico DUPLICADO entre os nos: {s1['ipaddr']} (cada no precisa de IP unico)")
    elif s1["ipaddr"] and s2["ipaddr"]:
        print(f"  ok IPs fisicos distintos: principal={s1['ipaddr']} / secundario={s2['ipaddr']}")
    if s1["ipaddrv6"] and s1["ipaddrv6"] == s2["ipaddrv6"]:
        print(f"  !! IPv6 fisico DUPLICADO entre os nos: {s1['ipaddrv6']}")
    if not s1["enable"]:
        print("  !! Interface DESABILITADA no principal (VIP CARP nao sobe)")
    if not s2["enable"]:
        print("  !! Interface DESABILITADA no secundario (VIP CARP nao sobe)")


def main():
    ap = argparse.ArgumentParser(description="Audita uma VLAN em backup pfSense/OPNsense; comparacao CARP e VLAN-irma sao opcionais.")
    ap.add_argument("config", help="config.xml do firewall (ou do no principal, se houver CARP)")
    ap.add_argument("--vlan", required=True, help="VLAN/interface alvo (tag, nome ou sufixo do if)")
    ap.add_argument("--carp", metavar="CONFIG2.xml", help="config.xml do no secundario (use SO se o ambiente tiver CARP)")
    ap.add_argument("--ref", help="VLAN/interface de referencia que funciona (acelerador opcional)")
    args = ap.parse_args()

    r1 = load(args.config)

    print("#" * 70)
    print(f"# ALVO: VLAN {args.vlan}")
    print("#" * 70)

    if args.carp:
        r2 = load(args.carp)
        _, s1 = report("PRINCIPAL", r1, args.vlan)
        _, s2 = report("SECUNDARIO (CARP)", r2, args.vlan)
        carp_checks(s1, s2)
    else:
        _, s1 = report("FIREWALL", r1, args.vlan)
        single_checks(s1)

    if args.ref:
        print("\n" + "#" * 70)
        print(f"# REFERENCIA (funciona): VLAN {args.ref}")
        print("#" * 70)
        report("PRINCIPAL", r1, args.ref)
        if args.carp:
            report("SECUNDARIO (CARP)", load(args.carp), args.ref)
        print("\n>>> Tudo que o ALVO tem de diferente da REFERENCIA (enable, contagem")
        print(">>> de regras fw/NAT, VIPs) e suspeito e merece verificacao.")


if __name__ == "__main__":
    main()
