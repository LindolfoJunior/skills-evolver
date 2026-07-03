# OPNsense

Cobre diagnóstico e configuração de firewall/gateway OPNsense. É um fork do pfSense e compartilha a base FreeBSD + `pf` (packet filter), então boa parte da lógica de `pfsense.md` se aplica — mas a ferramenta de gerência de serviços (`configctl`) e a estrutura de logs são diferentes. Se o ambiente combina OPNsense com pfSense, mikrotik.md também pode ser relevante do outro lado do túnel.

## Informações mínimas para diagnosticar

- Função no ambiente: firewall de borda, servidor de VPN, balanceamento de WAN?
- Acesso disponível: WebUI, SSH (console), ou acesso físico ao console?
- Se envolve VPN: protocolo (IPsec, OpenVPN, WireGuard) e o outro lado do túnel (ex: MikroTik).

## Comandos / locais de diagnóstico essenciais

A maior parte do diagnóstico é feito pela WebUI; via SSH/console (menu opção **8) Shell**) os comandos abaixo ajudam. Os comandos `pfctl` funcionam igual ao pfSense, já que o motor de firewall (`pf`) é o mesmo:

```sh
# Estado do firewall e conexões
pfctl -s info
pfctl -s state | head -50
pfctl -s rules

# Interfaces e rotas
ifconfig
netstat -rn

# Logs — OPNsense usa Syslog-NG, arquivos em /var/log/<aplicacao>/<aplicacao>_YYYYMMDD.log
# (diferente do pfSense, que usa o utilitário "clog" sobre /var/log/filter.log)
tail -100 /var/log/filter/filter_$(date +%Y%m%d).log
tail -100 /var/log/ipsec/ipsec_$(date +%Y%m%d).log
tail -100 /var/log/openvpn/openvpn_$(date +%Y%m%d).log

# Reiniciar/recarregar serviços via configctl (ferramenta de gerência de backend do OPNsense)
configctl filter reload          # recarrega regras de firewall sem reiniciar
configctl ipsec restart          # reinicia o serviço IPsec (strongSwan)
configctl openvpn restart

# Teste de conectividade
ping -c 4 <ip-destino>
traceroute <ip-destino>
```

No menu de console (acesso direto, sem WebUI) também estão disponíveis as opções **9) pfTop** (visão em tempo real do tráfego pelo firewall) e **10) Filter logs** (visualização rápida do log de firewall), úteis quando a WebUI está inacessível.

Na WebUI, os pontos mais úteis para diagnóstico são: **System ‣ Log Files ‣ General** (visão unificada de logs — cada serviço/plugin também tem sua própria aba de log agrupada nas próprias configurações, ex: VPN ‣ IPsec ‣ Log File), **VPN ‣ IPsec ‣ Status Overview** (estado das fases 1 e 2), **Firewall ‣ Diagnostics ‣ States** (conexões ativas no firewall), e **System ‣ Gateways** (saúde dos links WAN) — o caminho exato de alguns menus pode variar um pouco entre versões do OPNsense.

## Problemas comuns e correções

**Túnel IPsec não sobe ou cai:**
1. Em **VPN ‣ IPsec ‣ Status Overview**, verifique se a Fase 1 (peer) e Fase 2 (SAs) estão ativas.
2. Compare parâmetros de criptografia, autenticação, PFS e lifetime com o lado MikroTik (ver `mikrotik.md`) — assimetria aqui é a causa mais comum de falha, igual no pfSense.
3. Confirme se o IP do peer remoto configurado corresponde ao IP público atual do outro lado (se for dinâmico, isso pode ter mudado).
4. Verifique o log do dia: `tail -100 /var/log/ipsec/ipsec_$(date +%Y%m%d).log` (ou pela WebUI, na própria aba de log do IPsec) para a razão exata da negociação falhar.
5. Se uma alteração de configuração não refletiu no túnel ativo, `configctl ipsec restart` força a releitura sem precisar reiniciar o equipamento inteiro.

**Regra de firewall bloqueando tráfego inesperadamente:**
1. **Firewall ‣ Diagnostics ‣ States** para ver se o tráfego está chegando e sendo descartado.
2. Assim como no pfSense, as regras são avaliadas de cima para baixo, "first match wins" (com a ressalva de que floating rules e regras com "quick" têm precedência específica) — uma regra mais genérica acima pode estar capturando o tráfego antes da regra específica.
3. Use **Firewall ‣ Diagnostics ‣ Packet Capture** quando o log de firewall não for suficiente.
4. Depois de editar regras manualmente fora da WebUI (raro, mas possível via shell), `configctl filter reload` aplica sem esperar o próximo apply automático.

**WAN/gateway fora do ar ou instável:**
1. **System ‣ Gateways** mostra latência/perda de pacotes monitorados (dpinger).
2. Verifique se há failover configurado (Gateway Groups) e se está funcionando como esperado.

**Par em alta disponibilidade (CARP):** se há dois firewalls (master + backup), ver `firewall-ha-carp.md` — vale igual para OPNsense e pfSense.

**Auditoria de backup `config.xml` exportado:** se o caso é analisar arquivos de configuração (não o sistema ao vivo), ver `firewall-config-analysis.md` — o OPNsense usa `<opnsense>` como raiz em vez de `<pfsense>`, mas a estrutura das seções é equivalente.

## Cuidados antes de alterar

- Editar regras na interface WAN (ou na interface usada para gerência) tem alto risco de cortar o próprio acesso remoto — se o acesso é só remoto (sem console local/serial), adicione a nova regra antes de remover/alterar a antiga, e tenha um plano B de acesso (console físico, KVM, acesso fora de banda).
- Sempre exporte a configuração antes de mudanças maiores: **System ‣ Configuration ‣ Backups ‣ Download configuration**.
- Mudanças em VPN de produção podem cortar o túnel ativo até a reconfiguração do outro lado estar pronta — combine a janela de mudança com quem administra o outro lado (ex: MikroTik).
- `configctl` é uma ferramenta de backend poderosa — prefira sempre que possível fazer a mudança pela WebUI (que grava na configuração persistente) e usar `configctl` só para recarregar/reiniciar serviços, não para editar configuração diretamente via shell.
