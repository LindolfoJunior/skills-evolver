# MikroTik (RouterOS)

Cobre diagnóstico e configuração de roteadores MikroTik via RouterOS CLI (SSH ou Winbox terminal). Comandos abaixo usam a sintaxe nativa do RouterOS.

## Informações mínimas para diagnosticar

- Função do MikroTik no ambiente: gateway de borda, cliente VPN, roteador entre VLANs?
- IP de gerência e se o acesso é via SSH, Winbox, ou WebFig.
- Se envolve VPN: qual é o outro lado do túnel (ex: pfSense) e protocolo (IPSec, WireGuard, OpenVPN).

## Comandos de diagnóstico essenciais

```
# Identificação e interfaces
/system identity print
/system resource print
/interface print
/ip address print
/ip route print

# Firewall e NAT
/ip firewall filter print
/ip firewall nat print

# VPN (IPSec) — cliente
/ip ipsec policy print
/ip ipsec peer print
/ip ipsec active-peers print
/ip ipsec installed-sa print
/log print where topics~"ipsec"

# Conectividade
/ping address=<ip-destino>
/tool traceroute <ip-destino>

# Logs gerais
/log print
```

## Problemas comuns e correções

**Túnel VPN (IPSec) não conecta ou cai:**
1. `/ip ipsec active-peers print` — confirme se há uma fase 1 (peer) ativa.
2. `/ip ipsec installed-sa print` — confirme se as Security Associations da fase 2 estão instaladas.
3. `/log print where topics~"ipsec"` mostra a razão da falha (proposta incompatível, autenticação, etc.) — compare os parâmetros (criptografia, PFS, lifetime) com o lado pfSense/OPNsense (ver `pfsense.md` ou `opnsense.md`, dependendo do que o outro lado usa).
4. IP público dinâmico do MikroTik mudando é causa comum de queda de túnel quando o peer remoto espera IP fixo — confirme se o IP público é fixo ou dinâmico.

**Sem conectividade / rota não funciona:**
1. `/ip route print` para confirmar rota padrão e rotas específicas.
2. `/ping` e `/tool traceroute` a partir do MikroTik para isolar onde a conectividade para.
3. Verifique firewall (`/ip firewall filter print`) — regras "drop" mal posicionadas são causa comum de bloqueio inesperado.

**Performance / link instável:**
1. `/interface print stats` para ver erros/drops na interface.
2. Verifique se há duplicidade de IP ou loop de rede se houver instabilidade intermitente.

## Cuidados antes de alterar

- Alterar regras de firewall ou NAT remotamente tem risco de cortar o próprio acesso de gerência — sempre adicione/teste uma regra antes de remover a antiga, e tenha um plano de acesso alternativo (acesso físico ou console) antes de editar regras na interface usada para gerenciar o equipamento.
- Antes de editar configuração de VPN em produção, exporte a configuração atual: `/export file=backup-config`.
