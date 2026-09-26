# pfSense

Cobre diagnóstico e configuração de firewall/gateway pfSense — geralmente atuando como servidor de VPN (IPSec/OpenVPN/WireGuard) e firewall de borda.

## Informações mínimas para diagnosticar

- Função no ambiente: firewall de borda, servidor de VPN, balanceamento de WAN?
- Acesso disponível: WebUI, SSH, ou console?
- Se envolve VPN: protocolo e o outro lado do túnel (ex: MikroTik).

## Comandos / locais de diagnóstico essenciais

A maior parte do diagnóstico no pfSense é feito pela WebUI; via SSH (modo shell, opção 8 no console) os comandos abaixo ajudam:

```sh
# Estado do firewall e conexões
pfctl -s info
pfctl -s state | head -50
pfctl -s rules

# Interfaces e rotas
ifconfig
netstat -rn

# Logs (também disponíveis em Status > System Logs na WebUI)
clog /var/log/filter.log | tail -100
clog /var/log/ipsec.log | tail -100         # VPN IPSec
clog /var/log/openvpn.log | tail -100       # VPN OpenVPN

# Teste de conectividade
ping -c 4 <ip-destino>
traceroute <ip-destino>
```

Na WebUI, os pontos mais úteis para diagnóstico são: **Status > System Logs** (Firewall, VPN), **Status > IPsec** (estado das fases 1 e 2), **Diagnostics > States** (conexões ativas no firewall), e **Status > Gateways** (saúde dos links WAN).

## Problemas comuns e correções

**Túnel IPSec não sobe ou cai:**
1. Em **Status > IPsec**, verifique se a Fase 1 (peer) e Fase 2 (SAs) estão ativas.
2. Compare parâmetros de criptografia, autenticação, PFS e lifetime com o lado MikroTik (ver `mikrotik.md`) — assimetria aqui é a causa mais comum de falha.
3. Confirme se o IP do peer remoto configurado no pfSense corresponde ao IP público atual do MikroTik (se for dinâmico, isso pode ter mudado).
4. `clog /var/log/ipsec.log | tail -100` mostra a razão exata da negociação falhar.

**Regra de firewall bloqueando tráfego inesperadamente:**
1. **Diagnostics > States** para ver se o tráfego está chegando e sendo descartado.
2. Lembre que pfSense avalia regras de cima para baixo, "first match wins" — uma regra mais genérica acima pode estar capturando o tráfego antes da regra específica.
3. Use **Diagnostics > Packet Capture** quando o log de firewall não for suficiente.

**WAN/gateway fora do ar ou instável:**
1. **Status > Gateways** mostra latência/perda de pacotes monitorados.
2. Verifique se há failover configurado (Gateway Groups) e se está funcionando como esperado.

**NAT (port forward, outbound, 1:1):**
- **Port forward** (Firewall > NAT > Port Forward) encaminha chamadas de entrada da WAN para um host interno. Sem ele, serviços internos não recebem tráfego externo. Confirme que o IP público de destino e a porta batem, e que existe a regra de firewall associada (o pfSense costuma criar automaticamente, mas confira).
- **Outbound NAT** (Firewall > NAT > Outbound) define com qual IP público o tráfego de saída de cada rede interna sai. Em ambiente com múltiplos IPs públicos, a rede pode sair pelo IP errado se faltar a regra outbound específica.
- **NAT Reflection** permite que hosts internos acessem serviços publicados pelo IP público — confira o modo (ex: purenat) se acesso interno via IP público estiver falhando.

**Par em alta disponibilidade (CARP):** se há dois firewalls (master + backup), ver `firewall-ha-carp.md` — a lógica de VIP vs IP físico, vhid/advskew e os modos de falha de CARP são tratados lá.

**Auditoria de backup `config.xml` exportado:** se o caso é analisar arquivos de configuração (não o sistema ao vivo), ver `firewall-config-analysis.md`.

## Cuidados antes de alterar

- Editar regras na interface WAN tem alto risco de cortar o próprio acesso remoto ao pfSense — se o acesso é só remoto (sem console local), adicione a nova regra antes de remover/alterar a antiga, e tenha um plano B de acesso.
- Sempre exporte a configuração antes de mudanças maiores: **Diagnostics > Backup & Restore > Download configuration**.
- Mudanças em VPN de produção podem cortar o túnel ativo até a reconfiguração do outro lado (MikroTik) estar pronta — combine a janela de mudança com quem administra o outro lado.
