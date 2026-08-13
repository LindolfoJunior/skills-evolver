"""Tests for the pfSense config audit script.

The important guarantee here is the secret one: this tool is pointed at real
customer backups, and its output ends up in reports and chat transcripts. A test
that asserts no secret ever reaches the rendered output is worth more than any
of the parsing tests below.

Run via Document Lab:
    document-lab test-python <this directory>
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))

import pfsense_config_audit as audit  # noqa: E402

PSK = "SuperSecretPreSharedKey123"
SYNC_PASSWORD = "hunter2-sync-password"
USER_HASH = "$2y$10$abcdefghijklmnopqrstuv"

SAMPLE = f"""<?xml version="1.0"?>
<pfsense>
  <version>22.2</version>
  <revision>
    <time>1755079465</time>
    <username>admin@10.0.0.5</username>
    <description>saved a rule</description>
  </revision>
  <system>
    <hostname>fw1</hostname>
    <domain>example.net</domain>
    <user><name>admin</name><password>{USER_HASH}</password></user>
  </system>
  <interfaces>
    <lan>
      <if>vmx0</if><descr>MGMT</descr>
      <ipaddr>10.0.0.1</ipaddr><subnet>24</subnet><enable></enable>
    </lan>
    <opt1>
      <if>lagg0.105</if><descr>SERVERS</descr>
      <ipaddr>10.0.105.1</ipaddr><subnet>24</subnet><enable></enable>
    </opt1>
    <opt2>
      <if>lagg0.999</if><descr>DISABLED_SEGMENT</descr>
      <ipaddr>10.9.9.1</ipaddr><subnet>24</subnet>
    </opt2>
  </interfaces>
  <vlans>
    <vlan><vlanif>lagg0.105</vlanif><if>lagg0</if><tag>105</tag><descr>SERVERS</descr></vlan>
  </vlans>
  <laggs>
    <lagg><laggif>lagg0</laggif><members>vmx4,vmx5</members><proto>failover</proto><descr>LAG</descr></lagg>
  </laggs>
  <virtualip>
    <vip><mode>carp</mode><interface>opt1</interface><subnet>10.0.105.254</subnet>
      <subnet_bits>32</subnet_bits><vhid>17</vhid><advskew>0</advskew><descr>GW</descr>
      <uniqid>vip1234</uniqid></vip>
  </virtualip>
  <gateways>
    <gateway_item><name>ISP_A</name><interface>lan</interface><gateway>10.0.0.254</gateway>
      <ipprotocol>inet</ipprotocol><weight>1</weight></gateway_item>
    <gateway_item><name>ISP_B</name><interface>lan</interface><gateway>10.0.0.253</gateway>
      <ipprotocol>inet</ipprotocol><weight>15</weight></gateway_item>
    <gateway_group><name>ISP_GRP</name><trigger>down</trigger>
      <item>ISP_A|1|_vipabc</item><item>ISP_B|2|_vipabc</item></gateway_group>
    <defaultgw4>ISP_GRP</defaultgw4>
  </gateways>
  <staticroutes><route><network>192.168.50.0/24</network></route></staticroutes>
  <aliases>
    <alias><name>SERVERS</name><type>network</type><address>10.0.105.0/24</address></alias>
    <alias><name>ADMINS</name><type>host</type><address>10.0.0.5 10.0.0.6</address></alias>
    <alias><name>WEB</name><type>port</type><address>80 443</address></alias>
  </aliases>
  <filter>
    <rule>
      <type>pass</type><interface>lan</interface><ipprotocol>inet</ipprotocol>
      <protocol>tcp</protocol><descr>allow mgmt</descr><log></log>
      <source><address>10.0.0.0/24</address></source>
      <destination><any></any><port>443</port></destination>
    </rule>
    <rule>
      <type>block</type><interface>opt1</interface><ipprotocol>inet</ipprotocol>
      <descr>blocked and disabled</descr><disabled></disabled>
      <source><any></any></source><destination><any></any></destination>
    </rule>
    <rule>
      <type>pass</type><interface>opt1</interface><ipprotocol>inet</ipprotocol>
      <descr>policy routed</descr><gateway>ISP_GRP</gateway>
      <source><network>opt1</network></source><destination><any></any></destination>
    </rule>
  </filter>
  <nat>
    <outbound><mode>advanced</mode>
      <rule><interface>lan</interface></rule>
    </outbound>
    <rule>
      <interface>lan</interface><protocol>tcp</protocol><target>10.0.105.10</target>
      <local-port>443</local-port><descr>web</descr>
      <associated-rule-id>pass</associated-rule-id>
      <source><any></any></source><destination><address>203.0.113.10</address></destination>
    </rule>
    <onetoone><external>203.0.113.20</external></onetoone>
    <npt><source>fc00::/64</source></npt>
  </nat>
  <ipsec>
    <phase1>
      <descr>SITE_A</descr><interface>_vipabc</interface>
      <remote-gateway>0.0.0.0</remote-gateway><iketype>ikev2</iketype>
      <pre-shared-key>{PSK}</pre-shared-key>
    </phase1>
  </ipsec>
  <openvpn>
    <openvpn-server>
      <vpnid>1</vpnid><mode>server_tls_user</mode><protocol>UDP4</protocol>
      <local_port>1194</local_port><tunnel_network>10.212.0.0/24</tunnel_network>
      <description>RW</description><shared_key>{PSK}</shared_key>
    </openvpn-server>
  </openvpn>
  <unbound><enable></enable><dnssec></dnssec></unbound>
  <dnsmasq></dnsmasq>
  <dhcpd>
    <lan>
      <range><from>10.0.0.100</from><to>10.0.0.200</to></range>
      <gateway>10.0.0.254</gateway>
      <staticmap><mac>aa:bb:cc:dd:ee:ff</mac></staticmap>
    </lan>
  </dhcpd>
  <hasync>
    <pfsyncenabled>on</pfsyncenabled>
    <pfsyncinterface>opt1</pfsyncinterface>
    <pfsyncpeerip>10.0.105.2</pfsyncpeerip>
    <synchronizetoip>10.0.105.2</synchronizetoip>
    <username>sync.user</username>
    <password>{SYNC_PASSWORD}</password>
    <synchronizerules>on</synchronizerules>
    <synchronizenat>on</synchronizenat>
  </hasync>
  <shaper><queue><name>q1</name></queue></shaper>
  <dnshaper><pipe><name>p1</name></pipe></dnshaper>
  <installedpackages>
    <menu><name>ignore me</name></menu>
    <package><name>ignore me too</name></package>
    <snortglobal><rule><interface>lan</interface></rule></snortglobal>
    <zeek><enable>on</enable></zeek>
    <haproxy><enable>on</enable></haproxy>
  </installedpackages>
</pfsense>
"""


@pytest.fixture(scope="module")
def config_path(tmp_path_factory) -> str:
    path = tmp_path_factory.mktemp("cfg") / "config.xml"
    path.write_text(SAMPLE, encoding="utf-8")
    return str(path)


@pytest.fixture(scope="module")
def data(config_path) -> dict:
    return audit.build(config_path, check_expiry=False)


# -- the guarantee that matters ------------------------------------------------

@pytest.mark.parametrize("secret", [PSK, SYNC_PASSWORD, USER_HASH])
def test_no_secret_reaches_markdown(data, secret):
    assert secret not in audit.render_markdown(data)


@pytest.mark.parametrize("secret", [PSK, SYNC_PASSWORD, USER_HASH])
def test_no_secret_reaches_json(data, secret):
    assert secret not in json.dumps(data)


def test_ha_presence_stays_auditable_without_the_value(data):
    # The point of redaction is that the reader still learns HA sync is set up
    # and who it syncs to — only the credential disappears.
    assert data["ha"]["configured"] is True
    assert data["ha"]["config_sync_target"] == "10.0.105.2"
    assert data["ha"]["sync_user"] == "sync.user"
    assert SYNC_PASSWORD not in json.dumps(data["ha"])


# -- parsing -------------------------------------------------------------------

def test_rejects_opnsense_root(tmp_path):
    path = tmp_path / "opn.xml"
    path.write_text("<opnsense><version>1</version></opnsense>", encoding="utf-8")
    with pytest.raises(SystemExit):
        audit.build(str(path), check_expiry=False)


def test_system_metadata(data):
    assert data["system"]["hostname"] == "fw1.example.net"
    assert data["system"]["config_schema_version"] == "22.2"
    assert data["system"]["backup_taken"].startswith("2025-")


def test_interface_enable_uses_element_presence(data):
    by_name = {i["assignment"]: i for i in data["interfaces"]}
    assert by_name["lan"]["enabled"] is True
    # <enable> absent entirely means disabled, even though other fields are set.
    assert by_name["opt2"]["enabled"] is False
    assert by_name["opt1"]["description"] == "SERVERS"
    assert by_name["opt1"]["ipv4"] == "10.0.105.1/24"


def test_vlans_and_laggs(data):
    assert data["vlans"][0]["tag"] == "105"
    assert data["laggs"][0]["protocol"] == "failover"


def test_virtual_ips(data):
    vip = data["virtual_ips"][0]
    assert vip["mode"] == "carp"
    assert vip["vhid"] == "17"
    assert vip["address"] == "10.0.105.254/32"


def test_gateway_group_items_are_split(data):
    group = data["routing"]["groups"][0]
    assert data["routing"]["default_v4"] == "ISP_GRP"
    assert group["trigger"] == "down"
    assert group["members"][0] == {
        "gateway": "ISP_A",
        "tier": "1",
        "monitor_vip": "_vipabc",
    }


def test_alias_counts(data):
    assert data["aliases"]["by_type"] == {"network": 1, "host": 1, "port": 1}


def test_rule_accounting(data):
    rules = data["rules"]
    assert rules["total"] == 3
    assert rules["disabled"] == 1
    assert rules["policy_routed"] == 1
    assert rules["logged"] == 1
    assert rules["per_interface"] == {"opt1": 2, "lan": 1}


def test_rule_endpoints_render(data):
    first = data["rules"]["rules"][0]
    assert first["source"] == "10.0.0.0/24"
    assert first["destination"] == "any:443"


def test_nat(data):
    nat = data["nat"]
    assert nat["outbound_mode"] == "advanced"
    assert nat["outbound_rules"] == 1
    assert nat["port_forward_count"] == 1
    assert nat["port_forwards"][0]["rule_mode"] == "pass"
    assert nat["one_to_one"] == 1
    assert nat["npt"] == 1


def test_vpn(data):
    vpn = data["vpn"]
    assert vpn["ipsec_phase2_count"] == 0
    assert vpn["openvpn_servers"][0]["device"] == "ovpns1"
    assert vpn["openvpn_clients"] == []


def test_dhcp_scope(data):
    scope = data["dns_dhcp"]["dhcp_scopes"][0]
    assert scope["range"] == "10.0.0.100 - 10.0.0.200"
    assert scope["static_mappings"] == 1


def test_ha_synced_sections(data):
    assert data["ha"]["pfsync_enabled"] is True
    assert set(data["ha"]["synced_sections"]) == {"rules", "nat", "toip"}


def test_package_registry_noise_is_filtered(data):
    trees = data["packages"]["config_trees"]
    assert "menu" not in trees
    assert "package" not in trees
    assert {"snortglobal", "zeek", "haproxy"} <= set(trees)


def test_shaping_counts(data):
    assert data["shaping"]["altq_queues"] == 1
    assert data["shaping"]["limiters"] == 1
    assert data["shaping"]["static_routes"] == 1


# -- migration flags -----------------------------------------------------------

def test_migration_flags_cover_the_hard_cases(data):
    joined = " ".join(data["migration_flags"])
    assert "Snort" in joined
    assert "Zeek" in joined
    assert "HAProxy" in joined
    assert "ALTQ" in joined
    assert "Outbound NAT is Manual" in joined
    assert "NPTv6" in joined
    assert "no phase 2" in joined
    assert "HA is configured" in joined


def test_markdown_resolves_assignments_to_descriptions(data):
    rendered = audit.render_markdown(data)
    # optN identifiers are meaningless to a reader; descriptions must appear.
    assert "SERVERS" in rendered
    assert "MGMT" in rendered
