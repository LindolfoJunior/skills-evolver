# Switches Gerenciáveis (HP, 3Com, Intelbras)

Cobre switches L2/L2+/L3 gerenciáveis dessas três marcas, normalmente usados para segmentação por VLAN entre firewall (pfSense/OPNsense), APs, servidores e estações. Cada marca/linha usa uma sintaxe de CLI bem diferente — o primeiro passo é identificar qual é antes de pedir qualquer comando.

## Como identificar qual CLI está rodando

- **HP ProVision** (linha ProCurve clássica e os ArubaOS-Switch atuais — ex: 1810, 1820, 2530, 2540, 2920, 2930): prompt do tipo `HP-Switch#`, terminologia própria (**tagged**/**untagged** em vez de trunk/access).
- **HP Comware** (linha herdada da antiga parceria H3C — ex: HP A5500, 5120, 5500 EI/HI) e **3Com** (linha 4200G, 4500, 5500, 8800, também de origem H3C): prompt entre colchetes `[Sysname]`, comandos `display`/`system-view`. HP e 3Com nesses modelos compartilham essencialmente a mesma sintaxe.
- **Intelbras** (linha SG gerenciável L2/L2+): gerência primária via **Web em português**; também oferece CLI (Telnet/SSH) com sintaxe próxima da família Cisco/H3C (`switchport mode`, `switchport access vlan`).

Se não tiver certeza de qual é, peça ao usuário para rodar `show vlan` ou `display vlan` (o que responder sem erro indica a família) ou para descrever o prompt/banner exibido ao conectar.

## HP ProVision (ProCurve / ArubaOS-Switch clássico)

```
# Visualização
show vlan
show vlan ports <porta> detail
show running-config
show interfaces brief
show mac-address
ping <ip>

# Configuração de VLAN
configure
vlan <id>
   name "<nome>"
   untagged <portas>      # porta de acesso (equivalente ao "access" do Cisco)
   tagged <portas>         # porta trunk 802.1Q (equivalente ao "trunk" do Cisco)
   exit

# Agregação de link (trunk no sentido de LAG, não confundir com VLAN trunk)
trunk <portas> trk1 trunk    # estático
trunk <portas> trk1 lacp     # LACP
show trunk

write memory                 # salva a configuração em flash
```

Atenção à terminologia: no jargão HP ProVision, "tagged"/"untagged" descreve VLAN trunk/access, enquanto "trunk" se refere a agregação de links (LAG) — diferente do uso comum em Cisco, onde "trunk" é sempre sobre VLAN.

## HP Comware / 3Com (herança H3C)

```
# Visualização (modo usuário, prompt <Sysname>)
display vlan all
display current-configuration
display interface brief
display mac-address
ping <ip>

# Configuração (entrar em system-view, prompt muda para [Sysname])
system-view
vlan <id>
   name <nome>
   quit
interface GigabitEthernet1/0/<porta>
   port link-type access          # ou trunk, ou hybrid
   port access vlan <id>          # se access
   port trunk permit vlan <id-ou-all>   # se trunk
   quit
save                              # salva a configuração
```

## Intelbras (linha SG — switches gerenciáveis L2/L2+)

A gerência mais comum é pela **interface Web** (em português): menu **VLAN > VLAN > Modo** para definir o tipo de porta (Access/Trunk/Hybrid) e **Configurações rápidas > Configurar VLAN** para criar VLANs e associar portas. Para automação ou acesso mais rápido, há também CLI via Telnet/SSH:

```
# Visualização (qualquer modo de comando)
show vlan
show vlan brief
show interface switchport
show running-config

# Configuração
configure terminal
vlan <id>
   name "<nome>"
   exit
interface gigabitEthernet 1/0/<porta>
   switchport mode {access | trunk | general}
   switchport access vlan <id>            # se access
   switchport trunk allowed vlan <id>     # se trunk
   exit
write                                      # salva (alguns modelos: copy running-config startup-config)
```

Nota: o modo **general** no Intelbras (equivalente ao "hybrid" em outras marcas) aceita tráfego tagged e untagged na mesma porta ao mesmo tempo — diferente de um trunk "puro", que só aceita tagged.

## Problemas comuns e correções (aplicável às três marcas)

**Porta não comunica depois de uma mudança de VLAN:**
1. Confirme se o modo da porta (access/trunk/untagged/tagged/general) e a lista de VLANs permitidas batem dos dois lados do link (switch-switch ou switch-firewall/roteador).
2. Lembre que terminologia difere entre marcas — "tagged" (HP ProVision) e "trunk allowed vlan" (Comware/Intelbras) descrevem o mesmo conceito.

**Perda de acesso de gerência após mudar VLAN/trunk:**
- Maior risco ao mexer na VLAN de gerência do próprio switch ou em um link de uplink — sempre confirme um plano de acesso alternativo (console serial, acesso físico) antes de aplicar, igual ao cuidado já descrito para MikroTik/pfSense/OPNsense.

**Sem comunicação entre VLANs:**
- Um switch L2 puro não roteia entre VLANs — o roteamento precisa existir em algum ponto (interface roteada no firewall/DC, ou um switch L3 com SVI e rota configurada). Se o ambiente espera inter-VLAN routing e não está funcionando, confirme onde o roteamento deveria estar acontecendo antes de suspeitar do switch.

**Loop de rede / instabilidade intermitente:**
- Verifique se o Spanning Tree (STP/RSTP/MSTP) está habilitado. Portas entrando e saindo de "blocking" repetidamente, ou quedas de toda a rede ao conectar um cabo, são sinais clássicos de loop físico (ex: cabo de rede ligando dois pontos da mesma rede sem STP habilitado).

**Sem link ou link instável entre equipamentos de marcas diferentes:**
- Problemas de negociação automática de velocidade/duplex entre fabricantes diferentes são comuns. Se a auto-negociação não resolver, fixar velocidade/duplex manualmente nos dois lados costuma ser o próximo passo.

## Cuidados antes de alterar

- Sempre confirme a topologia (o que está conectado em cada porta) antes de mudar VLAN de um uplink ou trunk entre switches — um erro aqui pode isolar um segmento inteiro da rede, não só uma porta.
- Só salve a configuração (`write memory` no HP ProVision, `save` no Comware, `write`/`copy running-config startup-config` no Intelbras) depois de validar que a mudança funcionou — uma configuração ruim salva sobrevive a um reboot, uma configuração ruim não salva não.
- Exporte/baixe a configuração atual antes de mudanças maiores: pela WebUI nos Intelbras, ou via `display current-configuration`/backup TFTP nos HP Comware/3Com.
