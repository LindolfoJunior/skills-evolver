# CARP / Alta Disponibilidade de Firewall (pfSense / OPNsense)

Cobre pares de firewall em alta disponibilidade (HA) usando CARP. Aplica-se igualmente a pfSense e OPNsense, já que ambos herdam CARP/pfsync do FreeBSD. Use junto com `pfsense.md` ou `opnsense.md` e, para análise de backups exportados, com `firewall-config-analysis.md`.

## Modelo mental: o que é único e o que é compartilhado

Em um par CARP ativo/passivo (master/backup), por **interface/VLAN** existem três endereços, e confundir os papéis é a causa de quase todo problema de CARP:

| Endereço | Quantidade | Papel |
|---|---|---|
| IP físico do nó A (master) | 1 por nó | Endereço real da interface no FW1. Único. |
| IP físico do nó B (backup) | 1 por nó | Endereço real da interface no FW2. **Tem que ser diferente do FW1.** |
| VIP CARP | 1 compartilhado | Endereço virtual que "flutua" para o nó master. É o **gateway que os clientes da VLAN usam**. |

Regra de ouro: **os dois IPs físicos são diferentes entre si; o VIP é igual nos dois nós (porque é o mesmo objeto compartilhado).** Um padrão comum de numeração é master = `.253`, backup = `.254`, VIP = `.1` (foi exatamente o padrão do ambiente analisado). Se os dois nós aparecem com o mesmo IP físico, isso é conflito de IP na rede e o CARP não opera — não é uma escolha de design.

## Parâmetros que definem master vs backup

Cada VIP CARP tem um `vhid` (ID do grupo de redundância, igual nos dois nós) e parâmetros de prioridade:

- **advskew** — "atraso" no anúncio. Menor = maior prioridade. O master usa advskew baixo (tipicamente 0); o backup usa advskew alto (tipicamente 100). 
- **advbase** — intervalo base de anúncio (normalmente 1). Igual nos dois.
- **senha do grupo CARP** — tem que ser idêntica nos dois nós para o mesmo vhid.

Então, para um par saudável: mesmo `vhid`, mesma senha, mesmo `advbase`, e `advskew` baixo no master / alto no backup. Se os dois lados tiverem o mesmo advskew, você terá disputa de master (split-brain) ou comportamento indefinido.

## Pré-condições para um VIP CARP subir

Um VIP CARP só assume estado MASTER se **todas** estas condições estão satisfeitas:

1. A interface física/VLAN onde o VIP vive está **habilitada** (em pfSense/OPNsense, isso é a flag "Enable interface" — no config.xml, a presença da tag `<enable>` dentro do bloco da interface). Interface desabilitada = VIP nunca sobe, mesmo com todo o resto correto.
2. O IP físico do nó na interface é válido e único.
3. Há comunicação de CARP entre os nós (camada 2 na VLAN correspondente).
4. A senha e o vhid do grupo batem entre os nós.

Ao diagnosticar "o gateway de uma VLAN não responde em um par CARP", verifique essas quatro coisas antes de suspeitar de roteamento ou firewall.

## Sincronização entre os nós

- **Config sync (XMLRPC)** — replica a configuração do master para o backup. Importante: nem tudo é sincronizado automaticamente, e a criação de uma interface/VLAN nova frequentemente precisa ser feita/conferida nos dois nós. Não assuma que algo configurado só no master existe no backup — confirme.
- **pfsync** — sincroniza a tabela de estados de conexão, para que um failover não derrube as sessões ativas. É um serviço separado da config sync.

## Onde verificar o estado (ao vivo)

- pfSense: **Status → CARP (failover)** — mostra cada vhid como MASTER ou BACKUP em cada nó. O esperado: master MASTER, backup BACKUP, para todos os vhids.
- OPNsense: **Interfaces → Virtual IPs → Status**.
- Um vhid em estado "INIT" ou ambos os nós como MASTER (split-brain) indica problema — tipicamente interface desabilitada, falha de comunicação L2 na VLAN, ou senha/vhid divergentes.

## Problemas comuns (casados — costumam aparecer juntos)

1. **IP físico duplicado no backup** — o backup ficou com o mesmo IP do master. Corrija o IP do backup para o valor único (ex: `.254`). Conflito de IP + CARP quebrado.
2. **Interface desabilitada** — falta o "Enable interface" em um ou ambos os nós. O VIP não sobe. Habilite nos dois.
3. **advskew igual nos dois lados** — disputa de master. Ajuste o backup para advskew alto.
4. **Senha/vhid divergentes** — os nós não se reconhecem como o mesmo grupo. Ambos podem virar master.
5. **Config presente só no master** — uma VLAN/regra criada no master e não replicada ao backup. Após um failover, o serviço some. Confirme paridade dos dois nós.

## Cuidados antes de alterar

- Em um par em produção, mexer no nó master pode disparar failover para o backup. Se o backup estiver com configuração incompleta, o failover causa indisponibilidade. Garanta paridade de config antes de testar failover.
- Sempre exporte o backup de **ambos** os nós antes de mudanças (cada um tem seu próprio config.xml).
- Ao corrigir IPs físicos, lembre que o gateway dos clientes é o VIP, não o IP físico — não troque o gateway dos clientes ao corrigir o IP físico de um nó.
