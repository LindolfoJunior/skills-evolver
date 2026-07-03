# Análise de Backups de Configuração (config.xml — pfSense / OPNsense)

Cobre o caso de **analisar arquivos de configuração exportados** (`config.xml`) de pfSense/OPNsense, em vez de diagnosticar um sistema ao vivo. Esse é o modo certo quando o usuário anexa um backup e pede uma análise de correção. Para conceitos de CARP, ver `firewall-ha-carp.md`.

O padrão é analisar **um único `config.xml`** — a IA já sabe como deve ser uma configuração válida de pfSense/OPNsense, então a auditoria não depende de ter um segundo arquivo para comparar. Há dois casos em que entra um segundo arquivo, e só esses:

- **Ambiente com CARP:** o usuário informa que há um par (firewall principal + secundário) e fornece os dois `config.xml`. Aí sim compara-se principal × secundário para validar a paridade do par (IPs físicos únicos, mesmo vhid, interface habilitada nos dois, etc. — ver `firewall-ha-carp.md`). Se o usuário não mencionar CARP nem fornecer o segundo arquivo, não peça nem pressuponha um segundo firewall.
- **Acelerador opcional por convenção do ambiente:** comparar a VLAN problemática contra uma VLAN-irmã que funciona (ver abaixo). É opcional, não uma regra.

## Acelerador opcional: comparar contra uma VLAN-irmã que funciona

A IA sabe o que é uma configuração *válida* em geral, mas não sabe o que é o *pretendido naquele ambiente específico*: o esquema de numeração de IP da casa, o padrão de nomes, quais portas aquele cliente realmente publica para a VPS, o modo de NAT reflection adotado, etc. Quando existe no mesmo config uma VLAN análoga que comprovadamente funciona (no caso real, a VLAN106 serviu de referência para a VLAN104), compará-las revela essas convenções e acelera o diagnóstico — tudo que diverge da irmã funcional vira suspeito.

Use isso como atalho quando for útil e quando o usuário puder apontar uma irmã funcional, **não como etapa obrigatória**. Sem uma irmã de referência, audite a VLAN diretamente contra o que se espera de uma configuração correta (checklist abaixo). O script `scripts/pfsense-vlan-compare.py` aceita tanto a análise de um config isolado quanto a comparação opcional contra uma VLAN de referência e/ou contra o config do par CARP.

## Mapa do config.xml — onde cada coisa mora

Um `config.xml` de pfSense/OPNsense tem, no nível raiz `<pfsense>` (ou `<opnsense>`), as seções relevantes para esse tipo de análise:

| Seção | O que contém | O que checar por interface/VLAN |
|---|---|---|
| `<interfaces>` | Blocos por interface lógica (`<opt16>`, `<lan>`, etc.) | `<descr>` (nome), `<if>` (ex: `lagg0.104`), `<ipaddr>`/`<subnet>`, `<ipaddrv6>`, e **a presença da tag `<enable>`** (ausente = interface desabilitada) |
| `<vlans>` | Definição de cada VLAN | `<if>` (interface pai), `<tag>` (ID da VLAN), `<vlanif>` |
| `<virtualip>` | VIPs, incluindo CARP | `<mode>carp</mode>`, `<interface>`, `<vhid>`, `<advskew>`, `<advbase>`, `<subnet>` (o endereço do VIP), `<descr>` |
| `<nat>` | Port forward (`<rule>`), `<outbound>` (`<rule>`), `<onetoone>` | regras que referenciam a interface/IP público da VLAN |
| `<filter>` | Regras de firewall (`<rule>`) | `<interface>` apontando para a interface da VLAN; contagem e conteúdo das regras |
| `<openvpn>` | `<openvpn-server>` / `<openvpn-client>` | `<local_network>`, `<custom_options>` (push routes), `<tunnel_network>`, certificados |
| `<aliases>` | Aliases nomeados | `<name>`, `<type>` (host/network/port), `<address>` — confira se aliases referenciados em regras realmente existem |
| `<dhcpd>` | Escopos DHCP por interface | range, gateway (deve ser o VIP em ambiente CARP), reservas |

## Checklist de auditoria de uma VLAN (na ordem em que as falhas "escondem" umas às outras)

As falhas têm camadas: uma interface desabilitada torna inútil checar regras de firewall, e assim por diante. Verifique nesta ordem:

1. **Interface habilitada?** Tag `<enable>` presente? (Sem isso, nada mais importa — nem o VIP CARP sobe.)
2. **IP da interface coerente?** O IP físico e a subnet batem com a rede esperada da VLAN. *Se houver par CARP* (segundo config fornecido), além disso: IPs físicos diferentes entre os dois nós e VIP igual nos dois — ver `firewall-ha-carp.md`. Sem CARP, há só um IP a validar.
3. **Regras de firewall existem na interface?** pfSense/OPNsense é deny-all por padrão — zero regras na interface = todo tráfego bloqueado, mesmo com a interface ativa.
4. **NAT de entrada (port forward) existe na WAN?** Para a VLAN receber chamadas externas, precisa de port forward referenciando o IP público correto. Um alias de IP público que existe mas não é referenciado em nenhuma regra = chamadas chegam na WAN e são descartadas.
5. **NAT de saída (outbound) existe?** Sem outbound NAT mapeando a rede da VLAN para o IP público correto, o tráfego de saída sai pelo IP errado.
6. **VPN associada (se houver) valida e conecta?** Ver a seção "Validação do OpenVPN server" abaixo — não basta a rede anunciada estar certa; a VPN precisa realmente aceitar o cliente (TLS).
7. **Aliases referenciados existem?** Uma regra que aponta para um alias inexistente não funciona.

## Validação do OpenVPN server (fazer sempre que a VLAN tiver VPN associada)

Uma VLAN nova frequentemente vem com um OpenVPN server dedicado (foi o caso do ambiente analisado). Depois de criar/ajustar a VLAN, valide a VPN nestes pontos — os dois primeiros são os que mais impedem a conexão e passam despercebidos com facilidade:

1. **Certificate Depth (`cert_depth`) compatível com a cadeia de certificados** — este parâmetro define a profundidade máxima da cadeia que o servidor aceita de um cliente. Se a CA tem intermediárias, um `cert_depth` mais raso do que a cadeia real faz o servidor **rejeitar o certificado do cliente e o handshake TLS falha** (o cliente "não conecta", com erro de TLS). Regra prática: conte a cadeia do cliente — Cliente + 2 intermediárias + Server exige "Three (Client+2xIntermediate+Server)". Um valor menor bloqueia a conexão. **Não trate isso como parâmetro secundário: é causa direta de falha de conexão TLS.**
2. **CA e certificado do servidor corretos (`caref` / `certref`)** — a CA configurada no server tem que ser a mesma que emitiu os certificados de cliente; senão o cliente é rejeitado no TLS.
3. **Rede anunciada correta** — `local_network`/`local_networkv6` anuncia a rede da VLAN certa (não a de outra VLAN). Cuidado com o conflito `local_network` × push route em `custom_options`: se divergem, o `local_network` costuma prevalecer e anuncia a rede errada.
4. **`tunnel_network` única** — a sub-rede do túnel não pode sobrepor a de outro OpenVPN server no mesmo firewall, nem uma rede interna existente.
5. **Protocolo, modo e porta (`protocol` / `dev_mode` / `local_port`)** — batem com o que o cliente espera; a porta não colide com outro server e está publicada (ver item seguinte).
6. **Porta da VPN publicada e liberada** — se o server escuta atrás de NAT, precisa de port forward na WAN para a porta UDP/TCP da VPN, mais a regra de firewall permitindo. (Cruza com os itens 3 e 4 do checklist geral acima — no caso real, faltava justamente o port forward da porta 43104 da VPN.)
7. **TLS key (`tls` / `tls_type`)** — se usa tls-auth ou tls-crypt, cliente e servidor precisam da mesma chave e do mesmo tipo; divergência aqui também derruba o TLS.

Parâmetros como `dh_length`, buffers de envio/recepção (Send/Receive Buffer), UDP Fast I/O e Exit Notify afetam desempenho ou comportamento de reconexão, mas normalmente **não** são a causa de "não conecta" — não gaste o diagnóstico neles antes de confirmar os itens 1 a 7 acima.

## Verificação após a correção — não confie, confira

Quando o usuário aplicar as correções e enviar novos backups, **re-verifique cada item do checklist**, não só o que parecia mais óbvio. No caso real, a primeira rodada de correções resolveu só 1 dos 5 problemas — o restante continuou. Reporte explicitamente, item por item, o que foi corrigido e o que ainda está pendente, em vez de assumir que "aplicado" significa "corrigido".

## Cuidados

- Trabalhe sempre com cópias dos backups; nunca edite o config.xml e reimporte sem o usuário entender o risco (uma config.xml malformada pode deixar o firewall inacessível). Prefira instruir as mudanças pela WebUI, a menos que o usuário peça explicitamente edição de XML.
- IPs, senhas de CARP e chaves aparecem em texto no config.xml — trate o conteúdo como sensível e não o repita desnecessariamente na resposta.
