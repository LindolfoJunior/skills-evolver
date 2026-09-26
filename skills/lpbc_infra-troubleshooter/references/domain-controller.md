# Domain Controller (AD DS, DNS, DHCP, GPO)

Cobre Active Directory Domain Services, DNS, DHCP e Group Policy em Windows Server 2019 atuando como Domain Controller.

## Informações mínimas para diagnosticar (sintoma localizado)

Antes de pedir levantamento, identifique:
- Quantos DCs existem e qual é o afetado (ou se é incerto).
- O sintoma é em um usuário/máquina específico ou geral?
- Houve alguma mudança recente (GPO nova, patch, mudança de rede)?

Se a resposta for "não sei", use os comandos de descoberta abaixo no DC mais provável (geralmente o que detém o papel PDC Emulator).

## Comandos de diagnóstico essenciais

```powershell
# Identidade do domínio/floresta e papéis FSMO
Get-ADForest | Select-Object Name, ForestMode, RootDomain, Domains
Get-ADDomain | Select-Object Name, DomainMode, PDCEmulator, InfrastructureMaster, RIDMaster
netdom query fsmo

# Domain Controllers conhecidos
Get-ADDomainController -Filter * | Select-Object Name, IPv4Address, OperatingSystem, Site

# Saúde geral do DC (replicação, SYSVOL, DNS, etc.)
dcdiag /v
repadmin /replsummary
repadmin /showrepl

# DNS
Get-DnsServerZone | Format-Table ZoneName, ZoneType, IsReverseLookupZone
Get-DnsServerForwarder
Get-DnsServerResourceRecord -ZoneName "<dominio>" -RRType A | Format-Table HostName, RecordData

# DHCP
Get-DhcpServerv4Scope
Get-DhcpServerv4ScopeStatistics
Get-DhcpServerv4Lease -ScopeId <scope-id> | Select-Object IPAddress, ClientId, HostName, AddressState

# GPO
Get-GPO -All | Select-Object DisplayName, GpoStatus, ModificationTime
gpresult /r        # na máquina cliente afetada
gpresult /h report.html /f   # relatório detalhado na máquina cliente
```

## Problemas comuns e correções

**Máquinas não pegam IP (DHCP):**
1. Confirme se o serviço DHCP está rodando no servidor: `Get-Service DHCPServer`.
2. Verifique se o escopo correspondente à VLAN/subnet do cliente existe e está ativo: `Get-DhcpServerv4Scope`.
3. Verifique se o escopo não esgotou os endereços: `Get-DhcpServerv4ScopeStatistics`.
4. Se há DHCP Relay entre VLANs, confirme a configuração no switch/roteador (ver `mikrotik.md` se for o caso).
5. No cliente Windows, valide: `ipconfig /release`, `ipconfig /renew`, `ipconfig /all` — confira se o IP recebido é da subnet esperada.
6. Cuidado: nunca delete e recrie um escopo em produção sem antes exportar a configuração atual (`Export-DhcpServer`).

**Replicação falhando entre DCs:**
1. `repadmin /showrepl` em cada DC para localizar o erro específico (DNS, conectividade, USN rollback, etc.).
2. Verifique conectividade de rede e DNS entre os DCs antes de qualquer ação corretiva.
3. Erros de DNS geralmente aparecem antes de erros de replicação — resolva DNS primeiro.

**GPO não aplica em uma máquina específica:**
1. Na máquina afetada: `gpresult /r` para ver GPOs aplicadas e filtradas (e por quê).
2. Confirme que o objeto de computador está na OU correta e que não há um GPO de bloqueio (Block Inheritance) inesperado.
3. `gpupdate /force` e reinicie se a política exigir reinicialização.

**Esquecimento de papéis FSMO / DC fora do ar:**
- Não faça seize de FSMO como primeira ação. Tente trazer o DC original de volta primeiro.
- Seize só é apropriado quando o DC original está definitivamente fora e não vai voltar — é uma ação de risco (ver lista de pontos de risco no SKILL.md principal). Sempre confirme com o usuário antes.

## Cuidados antes de alterar

- Sempre confirme quantos DCs existem antes de reiniciar um deles.
- Mudanças em GPOs vinculadas ao domínio raiz ou a OUs grandes afetam muitos usuários — trate como ponto de risco.
- Faça backup do System State antes de mudanças estruturais grandes em AD: `wbadmin start systemstatebackup -backuptarget:<caminho>`.
